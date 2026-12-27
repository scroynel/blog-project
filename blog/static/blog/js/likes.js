document.addEventListener('click', async (event) => {
    const button = event.target.closest('.post-like-button, .comment-like-button');
    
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
        
        if (button.classList.contains('post-like-button')) {
            button.querySelector('.post-likes-count').textContent = data.likes_count;
        } else if (button.classList.contains('comment-like-button')) {
            button.querySelector('.comment-likes-count').textContent = data.likes_count;
        }

        button.classList.toggle('text-rose-500', data.is_liked);

    } catch (error) {
        console.error(error);
    } finally {
        button.disabled = false;
    }
});