const pageMotion = window.matchMedia('(prefers-reduced-motion: no-preference)');
const mouseMotion = window.matchMedia('(hover: hover) and (pointer: fine)');
const revealBlocks = document.querySelectorAll('.section-card, .record, .story-copy, .about-steps li');

if ('IntersectionObserver' in window) {
    const reveal = new IntersectionObserver((entries) => {
        let delay = 0;
        for (const entry of entries) {
            if (!entry.isIntersecting) continue;

            if (pageMotion.matches && entry.target.animate) {
                entry.target.animate(
                    [{ opacity: .22, translate: '0 28px' }, { opacity: 1, translate: '0 0' }],
                    { duration: 720, delay, easing: 'cubic-bezier(.22, 1, .36, 1)', fill: 'backwards' }
                );
                delay = Math.min(delay + 65, 260);
            }

            reveal.unobserve(entry.target);
        }
    }, { threshold: .15 });

    for (const block of revealBlocks) {
        reveal.observe(block);
    }
}

for (const hero of document.querySelectorAll('.photo-hero')) {
    const photo = hero.querySelector('.hero-photo');
    if (!photo) continue;

    hero.addEventListener('pointermove', (event) => {
        if (event.pointerType !== 'mouse' || !pageMotion.matches || !mouseMotion.matches) return;

        const box = hero.getBoundingClientRect();
        const x = (event.clientX - box.left) / box.width - .5;
        const y = (event.clientY - box.top) / box.height - .5;
        photo.style.setProperty('--photo-x', `${x * 16}px`);
        photo.style.setProperty('--photo-y', `${y * 10}px`);
    }, { passive: true });

    const resetPhoto = () => {
        photo.style.removeProperty('--photo-x');
        photo.style.removeProperty('--photo-y');
    };

    hero.addEventListener('pointerleave', resetPhoto);
    pageMotion.addEventListener('change', resetPhoto);
}


for (const button of document.querySelectorAll('.button.primary')) {
    button.addEventListener('pointermove', (event) => {
        if (event.pointerType !== 'mouse' || !pageMotion.matches || !mouseMotion.matches) return;

        const box = button.getBoundingClientRect();
        const x = (event.clientX - box.left) / box.width - .5;
        const y = (event.clientY - box.top) / box.height - .5;
        button.style.setProperty('--button-x', `${x * 9}px`);
        button.style.setProperty('--button-y', `${y * 6}px`);
    }, { passive: true });

    const resetButton = () => {
        button.style.removeProperty('--button-x');
        button.style.removeProperty('--button-y');
    };

    button.addEventListener('pointerleave', resetButton);
    pageMotion.addEventListener('change', resetButton);
}
