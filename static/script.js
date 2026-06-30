document.getElementById('scenario-form').addEventListener('submit', async function(event) {
    event.preventDefault();

    const formData = new FormData(event.target);
    const scenario = {};
    formData.forEach((value, key) => {
        if (key !== 'num_events') {
            scenario[key] = value;
        }
    });

    const numEvents = parseInt(formData.get('num_events')) || 5;

    const response = await fetch('/generate', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ scenario: scenario, num_events: numEvents })
    });

    const timeline = await response.json();
    displayTimeline(timeline);
});

function displayTimeline(timeline) {
    const timelineEventsDiv = document.getElementById('timeline-events');
    timelineEventsDiv.innerHTML = ''; // Clear previous events

    if (timeline.length === 0) {
        timelineEventsDiv.innerHTML = '<p>No events generated. Please try again.</p>';
        return;
    }

    timeline.forEach(event => {
        const eventElement = document.createElement('div');
        eventElement.classList.add('event');
        
        const year = event.year !== undefined ? `Year ${event.year}: ` : '';
        eventElement.innerHTML = `<h3>${year}${event.description}</h3>`;
        
        timelineEventsDiv.appendChild(eventElement);
    });
}
