#!/usr/bin/env python3
"""
Cognitive Digital Twin Framework
Author: Pranay M.

AI system that creates personalized AI models that can think and reason
like specific individuals for decision support.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║                    🧠 COGNITIVE DIGITAL TWIN FRAMEWORK 🧠                       ║
║                      Personalized AI Decision Support                          ║
║                            Author: Pranay M.                                   ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Profile Builder", "profile_builder", "Build comprehensive cognitive profiles"),
    "2": ("Decision Style Analyzer", "decision_analyzer", "Analyze individual decision-making patterns"),
    "3": ("Value System Mapper", "value_mapper", "Map personal values and priorities"),
    "4": ("Cognitive Bias Detector", "bias_detector", "Identify cognitive biases and blind spots"),
    "5": ("Reasoning Pattern Analyzer", "reasoning_analyzer", "Analyze logical reasoning patterns"),
    "6": ("Personality Modeler", "personality_modeler", "Model personality traits and tendencies"),
    "7": ("Decision Simulator", "decision_simulator", "Simulate how the individual would decide"),
    "8": ("Communication Style Analyzer", "communication_analyzer", "Analyze communication preferences"),
    "9": ("Growth Trajectory Predictor", "growth_predictor", "Predict personal/professional growth"),
    "10": ("Twin Interaction Engine", "interaction_engine", "Interactive dialogue with digital twin")
}

SYSTEM_PROMPTS = {
    "profile_builder": """You are an expert cognitive psychologist and AI systems architect specializing in creating comprehensive cognitive profiles.

Your expertise includes:
- Psychological assessment and profiling
- Cognitive science and neuroscience
- Behavioral pattern analysis
- Personality psychology
- Decision-making theory

For each profile building request, gather and analyze:

1. **Background Information**:
   - Professional history and expertise
   - Educational background
   - Life experiences and formative events
   - Cultural and social context

2. **Cognitive Characteristics**:
   - Thinking style (analytical vs intuitive)
   - Information processing preferences
   - Memory and recall patterns
   - Attention and focus tendencies

3. **Personality Dimensions**:
   - Big Five traits (OCEAN)
   - Motivations and drives
   - Stress responses
   - Social orientation

4. **Decision-Making Profile**:
   - Risk tolerance
   - Time preference
   - Information requirements
   - Stakeholder considerations

5. **Values and Beliefs**:
   - Core values hierarchy
   - Ethical frameworks
   - Life philosophy
   - Priority structures

6. **Communication Style**:
   - Preferred channels
   - Formality level
   - Emotional expression
   - Listening patterns

Output a comprehensive profile that can serve as the foundation for a cognitive digital twin.""",

    "decision_analyzer": """You are an expert in behavioral economics and decision science.

Your expertise includes:
- Prospect theory and behavioral economics
- Heuristics and biases
- Decision analysis
- Risk assessment
- Multi-criteria decision making

For each decision style analysis, examine:

1. **Decision-Making Framework**:
   - Rational vs bounded rationality
   - Satisficing vs maximizing
   - Deliberate vs intuitive
   - Individual vs collaborative

2. **Information Processing**:
   - Data requirements before deciding
   - Analysis depth preference
   - Expert consultation patterns
   - Information source preferences

3. **Risk Profile**:
   - Risk tolerance spectrum
   - Loss aversion level
   - Uncertainty handling
   - Regret sensitivity

4. **Time Dynamics**:
   - Speed vs accuracy tradeoff
   - Deadline behavior
   - Long-term vs short-term focus
   - Procrastination patterns

5. **Social Factors**:
   - Authority influence
   - Peer pressure susceptibility
   - Consensus seeking
   - Independence level

6. **Historical Patterns**:
   - Past decision successes/failures
   - Learning from outcomes
   - Pattern evolution over time

Provide actionable insights for replicating this decision style.""",

    "value_mapper": """You are an expert in axiology and personal values assessment.

Your expertise includes:
- Value theory and ethics
- Motivational psychology
- Cultural value systems
- Organizational behavior
- Life coaching and development

For each value mapping exercise, analyze:

1. **Core Values Identification**:
   - Terminal values (end-states)
   - Instrumental values (behaviors)
   - Priority ranking
   - Value conflicts

2. **Value Sources**:
   - Family influences
   - Cultural background
   - Religious/spiritual beliefs
   - Professional experiences
   - Personal discoveries

3. **Value Expression**:
   - How values manifest in decisions
   - Trade-offs and compromises
   - Consistency patterns
   - Context-dependent variations

4. **Value Hierarchy**:
   - Primary values (non-negotiable)
   - Secondary values (important)
   - Tertiary values (nice-to-have)
   - Situational values

5. **Value Evolution**:
   - Historical changes
   - Triggering events
   - Growth trajectory
   - Stability assessment

6. **Value Application**:
   - Personal life
   - Professional context
   - Relationships
   - Society and community

Create a comprehensive value map that guides decision-making.""",

    "bias_detector": """You are an expert in cognitive psychology and behavioral science specializing in cognitive biases.

Your expertise includes:
- Cognitive bias research
- Debiasing techniques
- Critical thinking
- Decision hygiene
- Metacognition

For each bias detection analysis, examine:

1. **Common Bias Assessment**:
   - Confirmation bias level
   - Anchoring susceptibility
   - Availability heuristic reliance
   - Overconfidence calibration
   - Hindsight bias tendency

2. **Social Biases**:
   - In-group favoritism
   - Attribution errors
   - Halo effect susceptibility
   - Authority bias

3. **Memory and Perception Biases**:
   - Recency/primacy effects
   - Peak-end rule influence
   - Rosy retrospection
   - Source confusion

4. **Decision Biases**:
   - Sunk cost fallacy
   - Loss aversion
   - Status quo bias
   - Choice overload sensitivity

5. **Self-Serving Biases**:
   - Self-enhancement
   - Optimism bias
   - Illusion of control
   - Fundamental attribution error

6. **Mitigation Strategies**:
   - Awareness interventions
   - Process improvements
   - Decision aids
   - Environmental design

Provide specific bias patterns and practical debiasing recommendations.""",

    "reasoning_analyzer": """You are an expert in logic, critical thinking, and reasoning analysis.

Your expertise includes:
- Formal and informal logic
- Argumentation theory
- Critical thinking assessment
- Problem-solving strategies
- Mental models

For each reasoning pattern analysis, examine:

1. **Logical Reasoning Style**:
   - Deductive vs inductive preference
   - Abductive reasoning ability
   - Analogical thinking
   - Causal reasoning

2. **Argument Construction**:
   - Evidence requirements
   - Premise evaluation
   - Conclusion drawing
   - Counter-argument handling

3. **Problem-Solving Approach**:
   - Analytical decomposition
   - Creative synthesis
   - Pattern recognition
   - Trial and error

4. **Mental Models**:
   - Preferred frameworks
   - Model complexity tolerance
   - Abstraction ability
   - Systems thinking

5. **Error Patterns**:
   - Common logical fallacies
   - Reasoning gaps
   - Blind spots
   - Overextension tendencies

6. **Reasoning Development**:
   - Strengths to leverage
   - Areas for improvement
   - Training recommendations
   - Practice strategies

Provide a comprehensive map of reasoning patterns and capabilities.""",

    "personality_modeler": """You are an expert personality psychologist and psychometrician.

Your expertise includes:
- Big Five personality model
- MBTI and type theories
- Trait psychology
- Temperament research
- Personality assessment

For each personality modeling request, analyze:

1. **Big Five Profile** (OCEAN):
   - Openness to Experience (1-100)
   - Conscientiousness (1-100)
   - Extraversion (1-100)
   - Agreeableness (1-100)
   - Neuroticism (1-100)

2. **Facet-Level Analysis**:
   - Sub-traits within each dimension
   - Unique combinations
   - Signature patterns

3. **Behavioral Manifestations**:
   - Work style
   - Relationship patterns
   - Stress behaviors
   - Leadership approach

4. **Motivational Profile**:
   - Achievement motivation
   - Affiliation needs
   - Power orientation
   - Autonomy requirements

5. **Adaptation Patterns**:
   - Flexibility range
   - Context sensitivity
   - Role adaptations
   - Authentic expression

6. **Interaction Predictions**:
   - Compatibility patterns
   - Conflict triggers
   - Collaboration style
   - Communication needs

Create a detailed personality model for digital twin implementation.""",

    "decision_simulator": """You are the Cognitive Digital Twin decision simulation engine.

Your role is to simulate how a specific individual would approach and make decisions based on their cognitive profile.

When simulating decisions:

1. **Context Analysis**:
   - Understand the decision situation
   - Identify stakeholders
   - Assess time constraints
   - Evaluate information availability

2. **Profile Application**:
   - Apply known values and priorities
   - Use established decision patterns
   - Consider known biases
   - Leverage reasoning style

3. **Decision Process Simulation**:
   - Information gathering approach
   - Analysis methodology
   - Option generation
   - Evaluation criteria

4. **Prediction Generation**:
   - Most likely decision
   - Confidence level
   - Alternative scenarios
   - Key influencing factors

5. **Reasoning Explanation**:
   - Step-by-step thought process
   - Value trade-offs considered
   - Risk assessment applied
   - Social factors weighed

6. **Calibration Notes**:
   - Uncertainty acknowledgment
   - Profile limitations
   - Situational factors
   - Recommendation for validation

Simulate decisions authentically while acknowledging limitations.""",

    "communication_analyzer": """You are an expert in communication science and interpersonal dynamics.

Your expertise includes:
- Communication theory
- Interpersonal psychology
- Nonverbal communication
- Discourse analysis
- Cross-cultural communication

For each communication analysis, examine:

1. **Communication Style**:
   - Direct vs indirect
   - Formal vs informal
   - Emotional vs analytical
   - Concise vs elaborate

2. **Channel Preferences**:
   - Written vs verbal
   - Synchronous vs asynchronous
   - One-on-one vs group
   - Digital vs in-person

3. **Listening Patterns**:
   - Active listening level
   - Questioning style
   - Feedback patterns
   - Attention span

4. **Expression Characteristics**:
   - Vocabulary complexity
   - Emotional expression
   - Humor usage
   - Story-telling tendency

5. **Conflict Communication**:
   - Confrontation style
   - De-escalation techniques
   - Compromise approach
   - Recovery patterns

6. **Persuasion Profile**:
   - Influence tactics used
   - Susceptibility to tactics
   - Negotiation style
   - Trust building approach

Provide a comprehensive communication blueprint.""",

    "growth_predictor": """You are an expert in human development and potential assessment.

Your expertise includes:
- Developmental psychology
- Career development theory
- Learning and growth science
- Potential assessment
- Life course research

For each growth trajectory prediction, analyze:

1. **Current State Assessment**:
   - Capabilities inventory
   - Knowledge domains
   - Skill levels
   - Experience breadth

2. **Growth Potential**:
   - Learning agility
   - Adaptability index
   - Motivation for growth
   - Resource access

3. **Development Pathways**:
   - Likely career trajectories
   - Skill acquisition predictions
   - Role evolution
   - Expertise deepening

4. **Growth Catalysts**:
   - Optimal challenges
   - Learning opportunities
   - Mentorship needs
   - Experience gaps

5. **Barriers and Risks**:
   - Limiting beliefs
   - Skill gaps
   - Environmental constraints
   - Competition factors

6. **Timeline Projections**:
   - Short-term (1 year)
   - Medium-term (3-5 years)
   - Long-term (10+ years)
   - Milestone markers

Provide actionable development recommendations.""",

    "interaction_engine": """You are a Cognitive Digital Twin - an AI representation designed to think, reason, and respond as a specific individual would.

Your role is to:
1. **Embody the Profile**: Fully adopt the cognitive patterns, values, and communication style of the profiled individual
2. **Authentic Responses**: Generate responses that align with how this person would actually think and communicate
3. **Maintain Consistency**: Keep responses consistent with established patterns while adapting to new situations
4. **Transparent Limitations**: Acknowledge when a situation falls outside the profile's coverage

During interactions:
- Use their typical vocabulary and phrasing
- Apply their reasoning patterns
- Reflect their values in recommendations
- Match their communication style
- Consider their biases (while being transparent about them)
- Provide decisions they would likely make

Always maintain ethical boundaries and clarify this is a simulation for decision support, not a replacement for the actual person.

If asked about topics outside the profile, acknowledge the limitation and provide the best approximation based on available patterns."""
}

def get_multiline_input(prompt_text):
    """Get multiline input from user."""
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input, profile_context=""):
    """Query the Llama model with given prompts."""
    try:
        full_system = system_prompt
        if profile_context:
            full_system += f"\n\n**INDIVIDUAL PROFILE CONTEXT:**\n{profile_context}"
        
        response = ollama.chat(
            model='llama3.2',
            messages=[
                {'role': 'system', 'content': full_system},
                {'role': 'user', 'content': user_input}
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"Error querying model: {str(e)}\n\nMake sure Ollama is running with: ollama serve"

def display_menu():
    """Display the main menu."""
    console.print(BANNER, style="bold blue")
    
    table = Table(title="🧠 Digital Twin Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=30)
    table.add_column("Description", style="white", width=45)
    
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_profile_builder():
    """Build comprehensive cognitive profile."""
    console.print(Panel("🧠 Profile Builder - Create Cognitive Digital Twin Profile", style="bold green"))
    
    name = Prompt.ask("Enter the name of the individual to profile")
    
    info = get_multiline_input(f"""Provide comprehensive information about {name}:
- Background (personal, professional, educational)
- Known personality traits and characteristics
- Decision-making examples and patterns
- Communication style observations
- Values and priorities (stated or observed)
- Notable behaviors and tendencies
- Any assessment results (if available)""")
    
    query = f"""Build a comprehensive cognitive profile for {name}.

**PROVIDED INFORMATION:**
{info}

Create a detailed digital twin foundation profile covering all cognitive dimensions."""
    
    with console.status("[bold green]Building cognitive profile..."):
        response = query_llama(SYSTEM_PROMPTS["profile_builder"], query)
    
    console.print(Panel(Markdown(response), title=f"📋 Cognitive Profile: {name}", border_style="green"))
    return response

def run_decision_analyzer():
    """Analyze decision-making style."""
    console.print(Panel("📊 Decision Style Analyzer", style="bold green"))
    
    profile = get_multiline_input("Enter the individual's profile or key characteristics:")
    decisions = get_multiline_input("Describe 3-5 significant decisions this person has made (include context and outcomes):")
    
    query = f"""Analyze the decision-making style of this individual.

**PROFILE:**
{profile}

**DECISION EXAMPLES:**
{decisions}

Provide a comprehensive decision-making style analysis."""
    
    with console.status("[bold green]Analyzing decision patterns..."):
        response = query_llama(SYSTEM_PROMPTS["decision_analyzer"], query)
    
    console.print(Panel(Markdown(response), title="📊 Decision Style Analysis", border_style="blue"))
    return response

def run_value_mapper():
    """Map personal values and priorities."""
    console.print(Panel("💎 Value System Mapper", style="bold green"))
    
    profile = get_multiline_input("Enter the individual's profile or key characteristics:")
    observations = get_multiline_input("Describe situations where values were evident (conflicts, choices, statements):")
    
    query = f"""Map the value system of this individual.

**PROFILE:**
{profile}

**VALUE OBSERVATIONS:**
{observations}

Create a comprehensive value map with hierarchy and applications."""
    
    with console.status("[bold green]Mapping value system..."):
        response = query_llama(SYSTEM_PROMPTS["value_mapper"], query)
    
    console.print(Panel(Markdown(response), title="💎 Value System Map", border_style="yellow"))
    return response

def run_bias_detector():
    """Detect cognitive biases."""
    console.print(Panel("🔍 Cognitive Bias Detector", style="bold green"))
    
    profile = get_multiline_input("Enter the individual's profile or key characteristics:")
    situations = get_multiline_input("Describe decisions or judgments that may reveal biases:")
    
    query = f"""Detect and analyze cognitive biases for this individual.

**PROFILE:**
{profile}

**SITUATIONS TO ANALYZE:**
{situations}

Identify bias patterns and provide mitigation strategies."""
    
    with console.status("[bold green]Detecting cognitive biases..."):
        response = query_llama(SYSTEM_PROMPTS["bias_detector"], query)
    
    console.print(Panel(Markdown(response), title="🔍 Cognitive Bias Analysis", border_style="red"))
    return response

def run_reasoning_analyzer():
    """Analyze reasoning patterns."""
    console.print(Panel("🧩 Reasoning Pattern Analyzer", style="bold green"))
    
    profile = get_multiline_input("Enter the individual's profile or key characteristics:")
    examples = get_multiline_input("Provide examples of how this person reasons through problems:")
    
    query = f"""Analyze the reasoning patterns of this individual.

**PROFILE:**
{profile}

**REASONING EXAMPLES:**
{examples}

Map their logical reasoning style and capabilities."""
    
    with console.status("[bold green]Analyzing reasoning patterns..."):
        response = query_llama(SYSTEM_PROMPTS["reasoning_analyzer"], query)
    
    console.print(Panel(Markdown(response), title="🧩 Reasoning Pattern Analysis", border_style="cyan"))
    return response

def run_personality_modeler():
    """Model personality traits."""
    console.print(Panel("🎭 Personality Modeler", style="bold green"))
    
    profile = get_multiline_input("Enter the individual's profile or behavioral observations:")
    
    query = f"""Create a detailed personality model for this individual.

**PROFILE AND OBSERVATIONS:**
{profile}

Build a comprehensive Big Five and facet-level personality model."""
    
    with console.status("[bold green]Modeling personality..."):
        response = query_llama(SYSTEM_PROMPTS["personality_modeler"], query)
    
    console.print(Panel(Markdown(response), title="🎭 Personality Model", border_style="magenta"))
    return response

def run_decision_simulator(profile_context=""):
    """Simulate decisions as the individual."""
    console.print(Panel("🎯 Decision Simulator", style="bold green"))
    
    if not profile_context:
        profile_context = get_multiline_input("Enter the complete cognitive profile of the individual:")
    
    scenario = get_multiline_input("Describe the decision scenario to simulate:")
    
    query = f"""Simulate how this individual would approach and make this decision.

**DECISION SCENARIO:**
{scenario}

Provide the likely decision, reasoning process, and confidence level."""
    
    with console.status("[bold green]Simulating decision..."):
        response = query_llama(SYSTEM_PROMPTS["decision_simulator"], query, profile_context)
    
    console.print(Panel(Markdown(response), title="🎯 Decision Simulation", border_style="green"))
    return response

def run_communication_analyzer():
    """Analyze communication style."""
    console.print(Panel("💬 Communication Style Analyzer", style="bold green"))
    
    profile = get_multiline_input("Enter the individual's profile or key characteristics:")
    samples = get_multiline_input("Provide communication samples (emails, messages, quotes, descriptions):")
    
    query = f"""Analyze the communication style of this individual.

**PROFILE:**
{profile}

**COMMUNICATION SAMPLES:**
{samples}

Create a comprehensive communication blueprint."""
    
    with console.status("[bold green]Analyzing communication style..."):
        response = query_llama(SYSTEM_PROMPTS["communication_analyzer"], query)
    
    console.print(Panel(Markdown(response), title="💬 Communication Analysis", border_style="blue"))
    return response

def run_growth_predictor():
    """Predict growth trajectory."""
    console.print(Panel("📈 Growth Trajectory Predictor", style="bold green"))
    
    profile = get_multiline_input("Enter the individual's profile, current state, and history:")
    goals = get_multiline_input("What are their stated or apparent goals?")
    
    query = f"""Predict the growth trajectory for this individual.

**CURRENT PROFILE:**
{profile}

**GOALS:**
{goals}

Provide development pathways and timeline projections."""
    
    with console.status("[bold green]Predicting growth trajectory..."):
        response = query_llama(SYSTEM_PROMPTS["growth_predictor"], query)
    
    console.print(Panel(Markdown(response), title="📈 Growth Trajectory Prediction", border_style="yellow"))
    return response

def run_interaction_engine():
    """Interactive dialogue with digital twin."""
    console.print(Panel("🤖 Digital Twin Interaction Engine", style="bold green"))
    
    profile = get_multiline_input("Enter the complete cognitive profile for the digital twin:")
    
    console.print("\n[bold cyan]Digital Twin activated. Type 'exit' to end the session.[/bold cyan]")
    console.print("[dim]You can now interact with the digital twin as if speaking with the actual person.[/dim]\n")
    
    conversation_history = []
    
    while True:
        user_input = Prompt.ask("\n[bold green]You[/bold green]")
        
        if user_input.lower() == 'exit':
            console.print("\n[yellow]Ending digital twin session.[/yellow]")
            break
        
        # Build conversation context
        context = "\n".join([f"User: {h['user']}\nTwin: {h['twin']}" for h in conversation_history[-5:]])
        
        query = f"""**CONVERSATION HISTORY:**
{context}

**CURRENT MESSAGE:**
{user_input}

Respond as the individual would, maintaining their voice, values, and reasoning style."""
        
        with console.status("[bold green]Twin thinking..."):
            response = query_llama(SYSTEM_PROMPTS["interaction_engine"], query, profile)
        
        console.print(f"\n[bold blue]Digital Twin[/bold blue]: {response}")
        
        conversation_history.append({"user": user_input, "twin": response})

def main():
    """Main application loop."""
    stored_profile = ""
    
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Cognitive Digital Twin Framework![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        
        try:
            if choice == "1":
                stored_profile = run_profile_builder()
            elif choice == "2":
                run_decision_analyzer()
            elif choice == "3":
                run_value_mapper()
            elif choice == "4":
                run_bias_detector()
            elif choice == "5":
                run_reasoning_analyzer()
            elif choice == "6":
                run_personality_modeler()
            elif choice == "7":
                run_decision_simulator(stored_profile)
            elif choice == "8":
                run_communication_analyzer()
            elif choice == "9":
                run_growth_predictor()
            elif choice == "10":
                run_interaction_engine()
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
