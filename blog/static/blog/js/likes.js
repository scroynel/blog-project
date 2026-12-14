document.addEventListener('click', async (event) => {
    const button = event.target.closest('.post-like-button');

    if (!button) return;

    button.disabled = true;

    try {
        const response = await fetch(button.dataset.url, {
            method: 'POST',
            headers: {
                'X-CSRFToken': document.querySelector(
                    '[name=csrfmiddlewaretoken]'
                ).value,
                'X-Requested-With': 'XMLHttpRequest'
            }
        });

        if (!response.ok) {
            throw new Error('Could not update like');
        }

        const data = await response.json();

        button.querySelector('.post-likes-count').textContent =
            data.likes_count;

        button.classList.toggle('liked', data.is_liked);

    } catch (error) {
        console.error(error);
    } finally {
        button.disabled = false;
    }
});