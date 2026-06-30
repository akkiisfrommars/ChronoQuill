from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# --- Core Logic ---
def generate_event(scenario, previous_event=None):
    event_templates = [
        "The {leader} of {nation} made a pivotal decision regarding {issue}.",
        "A major technological breakthrough in {field} occurred in {region}.",
        "A natural disaster struck {location}, impacting {population_group}.",
        "A diplomatic alliance was formed between {nation1} and {nation2} over {resource}.",
        "A significant cultural shift occurred, influenced by {movement}.",
        "A new philosophical idea, '{idea}', gained traction among {intellectuals}."
    ]
    
    if previous_event:
        # Influence next event based on previous one
        influence_templates = [
            "Following the {prev_outcome}, {leader} of {nation} faced {challenge}.",
            "The consequences of {prev_outcome} led to increased tensions in {region}.",
            "A direct result of {prev_outcome} was the discovery of {resource} in {location}."
        ]
        template = random.choice(influence_templates)
        
        # Simple placeholder replacements for influence
        prev_outcome = previous_event.get('outcome', 'unforeseen events')
        leader = scenario.get('leader', 'a prominent figure')
        nation = scenario.get('nation', 'a major power')
        challenge = scenario.get('challenge', 'significant opposition')
        region = scenario.get('region', 'a key area')
        resource = scenario.get('resource', 'a valuable commodity')
        location = scenario.get('location', 'a strategic point')
        population_group = scenario.get('population_group', 'the populace')
        movement = scenario.get('movement', 'a social movement')
        idea = scenario.get('idea', 'a revolutionary concept')
        intellectuals = scenario.get('intellectuals', 'scholars')
        nation1 = scenario.get('nation1', 'one country')
        nation2 = scenario.get('nation2', 'another country')
        field = scenario.get('field', 'a scientific field')
        issue = scenario.get('issue', 'a pressing matter')

        outcome = template.format(
            prev_outcome=prev_outcome,
            leader=leader,
            nation=nation,
            challenge=challenge,
            region=region,
            resource=resource,
            location=location,
            population_group=population_group,
            movement=movement,
            idea=idea,
            intellectuals=intellectuals,
            nation1=nation1,
            nation2=nation2,
            field=field,
            issue=issue
        )

    else:
        # Initial event generation
        leader = scenario.get('leader', 'a prominent figure')
        nation = scenario.get('nation', 'a major power')
        issue = scenario.get('issue', 'a pressing matter')
        field = scenario.get('field', 'a scientific field')
        region = scenario.get('region', 'a key area')
        location = scenario.get('location', 'a strategic point')
        population_group = scenario.get('population_group', 'the populace')
        movement = scenario.get('movement', 'a social movement')
        idea = scenario.get('idea', 'a revolutionary concept')
        intellectuals = scenario.get('intellectuals', 'scholars')
        nation1 = scenario.get('nation1', 'one country')
        nation2 = scenario.get('nation2', 'another country')
        resource = scenario.get('resource', 'a valuable commodity')

        template = random.choice(event_templates)
        outcome = template.format(
            leader=leader,
            nation=nation,
            issue=issue,
            field=field,
            region=region,
            location=location,
            population_group=population_group,
            movement=movement,
            idea=idea,
            intellectuals=intellectuals,
            nation1=nation1,
            nation2=nation2,
            resource=resource
        )

    return {
        "description": outcome,
        "year": (previous_event.get('year', 0) + random.randint(5, 50)) if previous_event else random.randint(1, 1000),
        "outcome": outcome # Simplified for now, could be more complex
    }

def generate_timeline(scenario, num_events=5):
    timeline = []
    for _ in range(num_events):
        previous_event = timeline[-1] if timeline else None
        new_event = generate_event(scenario, previous_event)
        timeline.append(new_event)
    return timeline

# --- Routes ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()
    scenario = data.get('scenario', {}) # Default to empty dict if not provided
    num_events = data.get('num_events', 5)
    
    timeline = generate_timeline(scenario, num_events)
    return jsonify(timeline)

if __name__ == '__main__':
    app.run(debug=True)
