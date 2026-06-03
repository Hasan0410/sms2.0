// ─── Auto-dismiss alerts ─────────────────────────────────────────
document.querySelectorAll('.alert').forEach(alert => {
    setTimeout(() => {
        alert.style.transition = 'opacity 0.5s';
        alert.style.opacity = '0';
        setTimeout(() => alert.remove(), 500);
    }, 4000);
});

// ─── Live search in student table ───────────────────────────────
const searchInput = document.getElementById('search');
if (searchInput) {
    searchInput.addEventListener('keyup', function () {
        const query = this.value.toLowerCase();
        document.querySelectorAll('.student-row').forEach(row => {
            const name = (row.dataset.name || '').toLowerCase();
            row.style.display = name.includes(query) ? '' : 'none';
        });
    });
}

// ─── Confirm deletes ─────────────────────────────────────────────
document.querySelectorAll('.btn-danger[href*="delete"]').forEach(btn => {
    btn.addEventListener('click', e => {
        if (!confirm('Are you sure you want to delete this?')) {
            e.preventDefault();
        }
    });
});
