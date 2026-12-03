const glassSurfaces = document.querySelectorAll('.site-header, .section-card, .record, .panel, .community, .photo-story, .site-footer');
const pointerEffects = window.matchMedia('(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)');
let litSurface;
let pendingFrame;
let mouseX;
let mouseY;

function clearLight() {
    cancelAnimationFrame(pendingFrame);
    pendingFrame = null;
    litSurface?.classList.remove('pointer-lit');
    litSurface = null;
}

function moveLight() {
    pendingFrame = null;
    let nearest;
    let nearestBox;
    let nearestDistance = 34;

    for (const surface of glassSurfaces) {
        const box = surface.getBoundingClientRect();
        const outsideX = Math.max(box.left - mouseX, mouseX - box.right, 0);
        const outsideY = Math.max(box.top - mouseY, mouseY - box.bottom, 0);
        const distance = Math.hypot(outsideX, outsideY);

        if (distance < nearestDistance) {
            nearest = surface;
            nearestBox = box;
            nearestDistance = distance;
        }
    }

    if (litSurface !== nearest) {
        litSurface?.classList.remove('pointer-lit');
        litSurface = nearest;
    }

    if (litSurface) {
        litSurface.style.setProperty('--light-x', `${mouseX - nearestBox.left}px`);
        litSurface.style.setProperty('--light-y', `${mouseY - nearestBox.top}px`);
        litSurface.style.setProperty('--light-strength', 1 - nearestDistance / 34);
        litSurface.classList.add('pointer-lit');
    }
}

document.addEventListener('pointermove', (event) => {
    if (event.pointerType !== 'mouse' || !pointerEffects.matches) return;

    mouseX = event.clientX;
    mouseY = event.clientY;
    if (!pendingFrame) pendingFrame = requestAnimationFrame(moveLight);
}, { passive: true });

document.documentElement.addEventListener('pointerleave', clearLight);
window.addEventListener('blur', clearLight);
window.addEventListener('scroll', clearLight, { passive: true });
pointerEffects.addEventListener('change', clearLight);
