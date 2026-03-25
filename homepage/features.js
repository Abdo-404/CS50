const alertTrigger = document.getElementById('alarm')
if (alertTrigger) {
    alertTrigger.addEventListener('click', () => {
        document.getElementById('message').append(`thank you for your support. `)
    })
}