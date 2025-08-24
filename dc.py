from pypresence import Presence
import time
import itertools
import random
import re

CLIENT_ID = "879745594850152499"  # Your Discord App Client ID
RPC = Presence(CLIENT_ID)
RPC.connect()

# Details (just animating dots)
details_list = [
    "💻 Vibe coding again 🙃",
    "💻 Vibe coding again 😵",
    "💻 Vibe coding again 🤪",
    "💻 Vibe coding again 😵‍💫",
    "💻 Vibe coding again 🫠"
]

# Base states with emojis
states_list = [
    "💬 Prompting",
    "🕵️ Stack Overflow diving",
    "💥 Breaking prod",
    "🧠 Feeling smart until I run the code",
    "🦆 Talking to the rubber duck",
    "🍝 Writing spaghetti",
    "☕ Living on coffee",
    "🔍 Searching for semicolons",
    "♻️ Refactoring again",
    "🤔 Pretending I know what I'm doing",
    "📋 Copy Pasting",
    "🔧 Debugging",
    "🔥 Roasting ChatGPT",
    "🚫 Error Blaming to AI",
    "🛠 Rewriting whole codebase cause of error",
    "💀 Vibe Debugging",
    "☠️ Vibe Deploying",
    "🌐 Googling the obvious",
    "🐞 Writing bugs professionally",
    "🩹 Fixing bugs I just created",
    "⚡ Ctrl+C Ctrl+V masterclass",
    "📝 Compiling Again",
    "🐞 Fixing One Bug Two Appear",
    "♾️ Infinite Looping",
    "❌ Missing Semicolon",
    "💻 Works On My Machine",
    "🦆 Rubber Duck Debugging",
    "🛠 Refactor All The Things",
    "✂️ Commenting Out Code",
    "🔢 Magic Numbering",
    "📜 Reading Legacy Code",
    "👴 Writing Legacy Code",
    "⚔️ Fixing Merge Conflicts",
    "🏎 Chasing Race Conditions",
    "👋 Hello Worlding",
    "🤯 Naming Is Hard",
    "📈 Over Engineering",
    "📉 Under Engineering",
    "📚 Stack Overflowing",
    "🔀 If Else Hell",
    "🔍 Typo Hunting",
    "💥 Creating Bugs",
    "🔧 Fixing Bugs",
    "♻️ Fixing My Fix",
    "🔍 Debugging Debugger",
    "🎯 Guessing And Checking",
    "🪲 Bug Driven Development",
    "❓ Feature Or Bug",
    "🧪 Can Reproduce It",
    "🐇 Heisenbug Hunting",
    "⚠️ Version Mismatch",
    "📦 Missing Dependency",
    "🚨 Update Broke It",
    "🛑 Null Pointer Life",
    "⏪ It Worked Yesterday",
    "☕ Coffee Overflow",
    "💤 Running On Caffeine",
    "🍵 Tea Driven Development",
    "⚡ Energy Drink Loop",
    "☕ Brewing Code",
    "🖥 Coffee Is Compiler",
    "🌙 Coding At 3 AM",
    "😴 Sleep Is For Noobs",
    "🦉 Awake And Coding",
    "📤 Git Pushing My Luck",
    "😬 Git Commit Regret",
    "↩️ Git Reverting",
    "🕵️ Git Blaming",
    "🌙 Git Pulling An All Nighter",
    "💥 Merge Conflict Master",
    "🚀 Git Force Push",
    "🕰 Git Amending History",
    "🙏 Git Rebase And Pray",
    "🍒 Git Cherry Picking",
    "🏃 Sprinting In Circles",
    "📢 Stand Up Forever",
    "🎟 Ticket Shuffling",
    "📚 Backlog Overflow",
    "🗂 JIRA-ing",
    "🪤 Scope Creeping",
    "🃏 Planning Poker Face",
    "📋 Kanban Karaoke",
    "🗣 Daily Scrumming",
    "🔄 Epic Refactoring",
    "🎨 CSS Is Hard",
    "🌀 JavaScript Fatigue",
    "⚛️ Reacting To Errors",
    "📦 Div Hell",
    "🌐 HTML-ing",
    "🎭 CSS Overriding",
    "📏 Grid Or Flex",
    "🚧 Bootstrap Breaking",
    "🏷 Class Naming War",
    "📐 Pixel Perfect-ish",
    "🤖 AI-ing",
    "☁️ Clouding",
    "🧩 Microservicing",
    "📦 Containerizing",
    "🔁 CI/CD-ing",
    "🚀 Deploying To Prod",
    "🐳 Docker Pulling",
    "🔌 API-ing",
    "🧹 Cache Busting",
    "🪶 Serverless-ing",
    "🏛 Monolith Maintaining"
]



# Case/style transformation functions
def to_camel_case(s):
    words = re.sub(r'[^A-Za-z0-9 ]+', '', s).split()
    return words[0].lower() + ''.join(w.capitalize() for w in words[1:])

def to_pascal_case(s):
    words = re.sub(r'[^A-Za-z0-9 ]+', '', s).split()
    return ''.join(w.capitalize() for w in words)

def to_snake_case(s):
    words = re.sub(r'[^A-Za-z0-9 ]+', '', s).split()
    return '_'.join(w.lower() for w in words)

def to_kebab_case(s):
    words = re.sub(r'[^A-Za-z0-9 ]+', '', s).split()
    return '-'.join(w.lower() for w in words)

def wrap_as_function(s):
    return to_camel_case(s) + "();"

def wrap_as_variable(s):
    return "_" + to_camel_case(s) + ";"

def wrap_as_xml(s):
    return f"<{to_pascal_case(s)}/>"

def wrap_as_html(s):
    return f"<{to_pascal_case(s)}>"

# All available transformations
transformations = [
    to_camel_case,
    to_pascal_case,
    to_snake_case,
    to_kebab_case,
    wrap_as_function,
    wrap_as_variable,
    wrap_as_xml,
    wrap_as_html
]

# Infinite cycles for details & states
details_cycle = itertools.cycle(details_list)
states_cycle = itertools.cycle(states_list)

# Static start time
start_time = time.time()

# Timers
last_details_change = 0
last_states_change = 0
details_interval = 2
states_interval = 10

# Current values
current_details = next(details_cycle)
current_state = next(states_cycle)

print("Rich Presence is active!")
try:
    while True:
        now = time.time()

        # Update details every X seconds
        if now - last_details_change >= details_interval:
            current_details = next(details_cycle)
            last_details_change = now

        # Update state every Y seconds with random style
        if now - last_states_change >= states_interval:
            base_state = next(states_cycle)
            emoji, text = base_state.split(" ", 1)  # separate emoji from text
            style_func = random.choice(transformations)
            styled_text = style_func(text)
            current_state = f"{emoji} {styled_text}"
            last_states_change = now

        # Send update to Discord
        RPC.update(
            details=current_details,
            state=current_state,
            start=start_time,
            large_image="vbcd",
            large_text="Vibe coding",
            small_image="claude"
        )

        time.sleep(1)
except KeyboardInterrupt:
    print("Rich Presence stopped.")
    RPC.clear()
    RPC.close()
