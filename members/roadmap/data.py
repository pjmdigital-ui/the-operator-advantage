"""Skills Roadmap content: one lesson per skill set in the members area.

Each set: title, intro, steps (stage name, note, [skills]), tips.
MASTER is the full path across all seven sets.
Edit here, then run: python3 members/roadmap/gen.py
"""

MASTER = {
    "title": "The Full Skills Roadmap",
    "sub": "How the seven skill sets work together, from research to a scaled campaign",
    "stages": [
        ("1", "Research", "Strategy + E5", ["Stage Five Market Decoder", "Research Genius", "Customer Interview", "Competitor Analysis"]),
        ("2", "Build the campaign", "E5", ["Primary Promise Genius", "Unique Mechanism Genius", "Marketing Argument Genius", "Big Idea Genius", "Headline Genius", "SIN Offer Genius"]),
        ("3", "Write the copy", "Copy + WOMP", ["Lead Genius", "Lead-to-Mechanism Bridge", "Secret Bullets", "Copy Close", "WOMP Enhancer", "Readability Simplifier"]),
        ("4", "Build and launch", "E5 + Funnel + Builder", ["Funnel Builder", "Order Bump", "Upsell Opener", "Email Sequences", "GoHighLevel Build Automation"]),
        ("5", "Measure and scale", "E5 + Strategy", ["E5 Evaluate", "Campaign Doctor", "E5 Enhance", "E5 Expand"]),
    ],
    "shortcut": "Shortcut: the E5 Method: Examine + Engineer skill runs stages 1 and 2 in one go. The Campaign Creation Sequence Coach checks each step with you.",
}

SETS = {
    "e5": {
        "name": "E5 Skills",
        "intro": "The E5 skills take you from research to a finished, scaled campaign. The Genius skills each handle one step. The Workflow skills run bigger stages and build your pages and emails.",
        "steps": [
            ("Build your foundation", "One skill per step. Each one ends with your E5 Campaign Brief, so the next skill picks up where the last one stopped.",
             ["Research Genius", "Primary Promise Genius", "Unique Mechanism Genius", "Marketing Argument Genius", "Big Idea Genius", "Headline Genius"]),
            ("Write the sales letter", "Write the opening, the turn to your mechanism and the offer.",
             ["Lead Genius", "Lead-to-Mechanism Bridge", "SIN Offer Genius"]),
            ("Build and follow up", "Lay the brief into pages, then write the emails that turn leads into customers.",
             ["Funnel Builder", "Email Sequences"]),
            ("Launch, improve, scale", "Test with a small funnel first, then improve what works and scale it.",
             ["E5 Evaluate", "E5 Enhance", "E5 Expand"]),
        ],
        "tips": [
            "<strong>Want it in one go?</strong> E5 Method: Examine + Engineer runs the whole foundation in order and saves each part as a brief.",
            "<strong>No mechanism on paper yet?</strong> Use Mechanism Genius Builder in place of Unique Mechanism Genius. It interviews you to find it.",
            "<strong>Emailing your list:</strong> use Broadcast Emails for promotions, re-engagement and updates.",
        ],
    },
    "copy": {
        "name": "Copy Skills",
        "intro": "Each Copy skill writes one piece of a sales message. Use them in this order when you write a full sales letter, or pick the one piece you need today.",
        "steps": [
            ("Plan the message", "Turn your notes, draft or expert interview into a clear outline.",
             ["Copy Structuring", "Sales Letter Beats"]),
            ("Get attention", "Write the first lines people see: hooks, subject lines and ads.",
             ["Hook Genius", "Subject Line Formulas", "Ads Genius"]),
            ("Build desire", "Show what they get and why they'll want it.",
             ["Secret Bullets", "Visceral Benefits"]),
            ("Make the offer", "Shape the offer, move into it and close.",
             ["Offer Idea Genius", "Offer Intro", "Copy Close"]),
            ("Raise order value", "Add to every sale at checkout and right after it.",
             ["Order Bump", "Upsell Opener"]),
            ("Polish", "Fix the layout and make it easy to read.",
             ["Sales Page Format", "Readability Simplifier"]),
        ],
        "tips": [
            "<strong>Selling on a call?</strong> Conversation Flow Sequencer plans the call from the opening to the close.",
            "<strong>Writing this week's email?</strong> Applied Insight Email turns a book, video or idea into one ready-to-send email.",
            "<strong>Publishing on YouTube?</strong> Video Growth Copywriter writes the title, thumbnail text and description.",
        ],
    },
    "womp": {
        "name": "WOMP Skills",
        "intro": "The WOMP skills use five emotional levers to move people to act. Score your copy first, then use the lever skills where the score is weakest, in the order a prospect feels them.",
        "steps": [
            ("Score your copy", "Find the levers your copy is missing and get the top five fixes.",
             ["WOMP Enhancer"]),
            ("Dopamine: get attention", "Make people curious enough to stop and read.",
             ["Dopamine Ad Hooks", "Dopamine Headlines", "Dopamine Webinar Teasers"]),
            ("Oxytocin: build trust", "Use stories and real client words.",
             ["Oxytocin Storytelling", "Oxytocin Testimonials"]),
            ("Serotonin: show status", "Show your authority and the value of what you offer.",
             ["Serotonin Authority Proof", "Serotonin Naming", "Serotonin Offer Stack"]),
            ("Endorphin: make it feel safe", "Make saying yes feel easy and risk-free.",
             ["Endorphin Ease Copy", "Endorphin Guarantee"]),
            ("Adrenaline: drive action", "Give people a real reason to act now.",
             ["Adrenaline Calls to Action", "Adrenaline Deadline Emails", "Adrenaline Flash Sale"]),
            ("After the sale", "Welcome new customers and calm buyer's remorse.",
             ["Oxytocin Welcome Email", "Endorphin Reassurance Email"]),
        ],
        "tips": [
            "<strong>Close the loop:</strong> run WOMP Enhancer again on the finished copy to check the score went up.",
            "<strong>Running a sale this week?</strong> Adrenaline Flash Sale writes the whole campaign. Add Adrenaline Deadline Emails for the last day.",
        ],
    },
    "strategy": {
        "name": "Strategy Skills",
        "intro": "The Strategy skills help you decide what to say, to whom and what to fix, before you write a word and after you launch.",
        "steps": [
            ("Understand your market", "Learn how your market thinks, what your customers say and what competitors are doing.",
             ["Stage Five Market Decoder", "Customer Interview", "Competitor Analysis", "Swipe Winner Analysis"]),
            ("Shape your message", "Find your angles and state why your mechanism works.",
             ["Angle Finder", "Marketing Thesis Builder"]),
            ("Plan the campaign", "Work through the 10-step campaign process with a green or red light at each step.",
             ["Campaign Creation Sequence Coach"]),
            ("Check before you launch", "Score your page and your offer, and fix the top priorities.",
             ["Message-Market Fit Analyzer", "Winning Offer Analyzer"]),
            ("After you launch", "Read your numbers, find what to fix first and decide what to send next.",
             ["Campaign Doctor", "Conversion Chunk Generator"]),
        ],
        "tips": [
            "<strong>Before a sales call or negotiation:</strong> practice with A6 Awareness Coach.",
            "<strong>Turning material into training:</strong> Playbook Creator makes a step-by-step playbook, and Quiz Genius writes the quiz.",
        ],
    },
    "funnel": {
        "name": "Funnel Skills",
        "intro": "The Funnel skills are fast builds for the pages and links that bring in sales. Use them in this order when you launch a page.",
        "steps": [
            ("Brief the project", "Write a short brief for a partner, contractor or team member.",
             ["Shareable Brief"]),
            ("Build the page", "Recreate an existing page as clean HTML, ready for your page builder.",
             ["Rebuild a Live Page in HTML"]),
            ("Build the checkout", "Add a value-stack sidebar to your order form.",
             ["Order Form Sidebar"]),
            ("Send traffic", "Create tracked links and copy for every social profile.",
             ["Social Bio Links"]),
        ],
        "tips": [
            "<strong>Writing for a client or founder?</strong> Run Client Voice Guardian on the copy before it goes out. It keeps their voice and checks every fact.",
            "<strong>Need the full funnel written?</strong> Funnel Builder and Email Sequences in the E5 Skills write the pages and follow-up.",
        ],
    },
    "builder": {
        "name": "Builder Skills",
        "intro": "The Builder skills are for people who build with Claude: GoHighLevel setups, email sends and a daily routine in Claude Code.",
        "steps": [
            ("Set up your project", "Give Claude your rules (brand names, copy rules, security) and a clean branch routine.",
             ["Project Rules and PR Flow"]),
            ("Build in GoHighLevel", "Use Build Automation in Claude Code, or Build in Chrome with the login you already have.",
             ["GoHighLevel Build Automation", "GoHighLevel Build in Chrome"]),
            ("Send your emails", "Build, test and send or schedule a broadcast to the right audience.",
             ["GoHighLevel Email Broadcast"]),
            ("Wrap up each day", "Get a plain-language summary of what got done and what's next.",
             ["End-of-Day Recap"]),
        ],
        "tips": [
            "<strong>Built your own skills?</strong> Skill Catalog Builder packages them to share or sell.",
            "<strong>Building a mobile app?</strong> React Native Text Fit fixes text that breaks at large font sizes.",
        ],
    },
    "course": {
        "name": "Course Skills",
        "intro": "The Course skills turn what you know into a book, a course and a community. Use them in this order.",
        "steps": [
            ("Capture your voice", "Create a style guide so everything Claude writes sounds like you.",
             ["Author Voice Capture"]),
            ("Finish the book", "Turn your manuscript into a print-ready PDF and Word file.",
             ["Book Polish"]),
            ("Plan the course", "Turn the book into lessons, worksheets, exercises and quizzes.",
             ["Book to Course"]),
            ("Record the lessons", "Build slide decks with speaker notes, then fit the notes to your recording time.",
             ["Recording Slide Decks", "Speaker Notes Trim"]),
            ("Launch the community", "Turn your lessons into a week-by-week membership program.",
             ["Course Community Program"]),
        ],
        "tips": [
            "<strong>Selling the course?</strong> The E5 Skills build the campaign, and the Copy Skills write the sales page.",
        ],
    },
}
