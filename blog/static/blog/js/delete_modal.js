document.addEventListener('click', (e) => {
    document.querySelectorAll('details[open]').forEach((menu) => {
        const clickOutside = !menu.contains(e.target);
        const chooseOption = e.target.closest('button, a') && menu.contains(e.target);

        if (clickOutside || chooseOption) {
            menu.open = false;
        }

    });
});