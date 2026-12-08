"""
DiffAugment (Zhao et al., 2020, "Differentiable Augmentation for
Data-Efficient GAN Training").

Idée : avec peu d'images (ici ~70 gribouillis), le discriminateur apprend
les vraies images par cœur et le générateur ne reçoit plus de signal utile.
On applique donc les MÊMES transformations aléatoires aux vraies ET aux
fausses images, juste avant le discriminateur. Comme toutes les opérations
sont différentiables, le gradient traverse l'augmentation et revient au
générateur, qui apprend quand même à produire des images non augmentées.

Les images sont attendues dans l'intervalle [-1, 1] (1 = blanc).
Les zones vides créées par le décalage ou la découpe sont remplies en
blanc (fill=1.0), comme le fond du papier des gribouillis.
"""
import torch
import torch.nn.functional as F


def diff_augment(x, policy='color,translation,cutout', fill=1.0):
    if not policy:
        return x
    for name in policy.split(','):
        for fn in AUGMENT_FNS[name.strip()]:
            x = fn(x, fill)
    return x.contiguous()


# --- Couleur : luminosité, saturation, contraste --------------------------
def rand_brightness(x, fill):
    return x + (torch.rand(x.size(0), 1, 1, 1, device=x.device) - 0.5)


def rand_saturation(x, fill):
    # Sans effet sur des images en niveaux de gris (1 canal), sans danger.
    x_mean = x.mean(dim=1, keepdim=True)
    return (x - x_mean) * (torch.rand(x.size(0), 1, 1, 1, device=x.device) * 2) + x_mean


def rand_contrast(x, fill):
    x_mean = x.mean(dim=[1, 2, 3], keepdim=True)
    return (x - x_mean) * (torch.rand(x.size(0), 1, 1, 1, device=x.device) + 0.5) + x_mean


# --- Décalage : jusqu'à 1/8 de la taille dans chaque direction -------------
def rand_translation(x, fill, ratio=0.125):
    b, _, h, w = x.shape
    shift_h, shift_w = int(h * ratio + 0.5), int(w * ratio + 0.5)
    dy = torch.randint(-shift_h, shift_h + 1, (b, 1, 1), device=x.device)
    dx = torch.randint(-shift_w, shift_w + 1, (b, 1, 1), device=x.device)
    grid_b, grid_y, grid_x = torch.meshgrid(
        torch.arange(b, device=x.device),
        torch.arange(h, device=x.device),
        torch.arange(w, device=x.device),
        indexing='ij',
    )
    # +1 car on ajoute une bordure d'un pixel (blanche) autour de l'image.
    grid_y = torch.clamp(grid_y + dy + 1, 0, h + 1)
    grid_x = torch.clamp(grid_x + dx + 1, 0, w + 1)
    x_pad = F.pad(x, [1, 1, 1, 1], value=fill)
    return x_pad.permute(0, 2, 3, 1)[grid_b, grid_y, grid_x].permute(0, 3, 1, 2)


# --- Découpe : efface un carré de la moitié de la taille de l'image -------
def rand_cutout(x, fill, ratio=0.5):
    b, _, h, w = x.shape
    cut_h, cut_w = int(h * ratio + 0.5), int(w * ratio + 0.5)
    cy = torch.randint(0, h, (b, 1, 1), device=x.device)
    cx = torch.randint(0, w, (b, 1, 1), device=x.device)
    ys = torch.arange(h, device=x.device).view(1, h, 1)
    xs = torch.arange(w, device=x.device).view(1, 1, w)
    inside = ((ys - cy).abs() * 2 < cut_h) & ((xs - cx).abs() * 2 < cut_w)
    return torch.where(inside.unsqueeze(1), torch.full_like(x, fill), x)


AUGMENT_FNS = {
    'color': [rand_brightness, rand_saturation, rand_contrast],
    'translation': [rand_translation],
    'cutout': [rand_cutout],
}
