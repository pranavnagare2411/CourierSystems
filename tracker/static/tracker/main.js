document.addEventListener('DOMContentLoaded', () => {
    // 1. Alert Banner Auto-dismiss
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        // Close button click
        const closeBtn = alert.querySelector('.alert-close');
        if (closeBtn) {
            closeBtn.addEventListener('click', () => {
                alert.style.opacity = '0';
                setTimeout(() => alert.remove(), 300);
            });
        }
        
        // Auto-close after 5 seconds
        setTimeout(() => {
            alert.style.transition = 'opacity 0.5s ease';
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 500);
        }, 5000);
    });

    // 2. Delete Confirmation Popup
    const deleteButtons = document.querySelectorAll('.btn-delete-confirm');
    deleteButtons.forEach(button => {
        button.addEventListener('click', (e) => {
            const trackingId = button.getAttribute('data-tracking-id') || 'this parcel';
            const confirmed = confirm(`Are you sure you want to delete parcel ${trackingId}? This will permanently remove the parcel and all tracking history records.`);
            if (!confirmed) {
                e.preventDefault();
            }
        });
    });

    // 3. Form Validation for Fields
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', (e) => {
            let isValid = true;
            const requiredFields = form.querySelectorAll('[required]');
            
            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    isValid = false;
                    field.classList.add('invalid-field');
                    
                    // Simple inline feedback
                    let feedback = field.parentNode.querySelector('.error-feedback');
                    if (!feedback) {
                        feedback = document.createElement('span');
                        feedback.className = 'error-feedback';
                        feedback.style.color = '#ef4444';
                        feedback.style.fontSize = '0.8rem';
                        feedback.style.marginTop = '0.25rem';
                        feedback.style.display = 'block';
                        feedback.innerText = 'This field is required.';
                        field.parentNode.appendChild(feedback);
                    }
                } else {
                    field.classList.remove('invalid-field');
                    const feedback = field.parentNode.querySelector('.error-feedback');
                    if (feedback) feedback.remove();
                }
            });

            // Specific Weight validations
            const weightField = form.querySelector('input[name="weight"]');
            if (weightField) {
                const weightVal = parseFloat(weightField.value);
                if (isNaN(weightVal) || weightVal <= 0) {
                    isValid = false;
                    alert("Weight must be a positive number greater than 0.");
                }
            }

            if (!isValid) {
                e.preventDefault();
            }
        });
    });

    // 4. Dynamic Tracking Progress Line Fill
    const progressContainer = document.querySelector('.track-progress');
    if (progressContainer) {
        const steps = progressContainer.querySelectorAll('.progress-step');
        const activeLine = progressContainer.querySelector('.progress-line-active');
        
        let lastActiveIndex = 0;
        steps.forEach((step, idx) => {
            if (step.classList.contains('active') || step.classList.contains('completed')) {
                lastActiveIndex = idx;
            }
        });
        
        if (activeLine && steps.length > 1) {
            // Calculate percentage based on last active index relative to total steps minus 1
            const percentage = (lastActiveIndex / (steps.length - 1)) * 100;
            setTimeout(() => {
                activeLine.style.width = `${percentage}%`;
            }, 100);
        }
    }
});
