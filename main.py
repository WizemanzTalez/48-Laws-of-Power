
#!/usr/bin/env python3

import os
import random
import textwrap

# Terminal colors
RESET = "\033[0m"
BOLD = "\033[1m"
GOLD = "\033[38;5;220m"
RED = "\033[38;5;160m"
GRAY = "\033[38;5;245m"
WHITE = "\033[97m"
GREEN = "\033[38;5;114m"

# The 48 Laws of Power
LAWS = [
    ("Never Outshine the Master",
     "Make those above you feel comfortably superior. "
     "Do not make them feel threatened by your abilities.",
     "At work, demonstrate your skills while giving leadership "
     "room to receive recognition."),

    ("Never Put Too Much Trust in Friends",
     "Understand that friendship and professional judgment "
     "are not always the same thing.",
     "Evaluate people by their actions, reliability, and skills."),

    ("Conceal Your Intentions",
     "Think carefully about what information you share and "
     "when you share it.",
     "Keep unfinished plans private until you are ready "
     "to present them."),

    ("Always Say Less Than Necessary",
     "Speak thoughtfully. Too many words can weaken "
     "your message.",
     "In a meeting, make your point clearly and avoid "
     "unnecessary explanations."),

    ("So Much Depends on Reputation",
     "Your reputation influences how people perceive "
     "your actions and decisions.",
     "Build trust by being consistent and keeping promises."),

    ("Court Attention at All Costs",
     "Visibility matters. Make your work and contributions "
     "recognizable.",
     "Document your projects and share meaningful results."),

    ("Get Others to Do the Work for You",
     "Understand delegation, teamwork, and how to use "
     "collective expertise.",
     "Divide a large project into tasks suited to "
     "each person's strengths."),

    ("Make Other People Come to You",
     "Create value that gives people a reason to approach "
     "you rather than constantly chasing opportunities.",
     "Develop a useful skill or resource that attracts "
     "collaboration."),

    ("Win Through Your Actions, Never Through Argument",
     "Demonstrations and results can communicate more "
     "effectively than arguments.",
     "Show a working prototype instead of endlessly "
     "debating an idea."),

    ("Infection: Avoid the Unhappy and Unlucky",
     "Recognize how persistent negativity and destructive "
     "behavior can affect your environment.",
     "Maintain boundaries with people who repeatedly "
     "undermine productive relationships."),

    ("Learn to Keep People Dependent on You",
     "Develop valuable skills and become someone "
     "others can rely on.",
     "Become knowledgeable in a technical area "
     "that helps your team succeed."),

    ("Use Selective Honesty and Generosity",
     "Sincere generosity and transparency can build "
     "lasting trust.",
     "Share useful knowledge and help others without "
     "expecting immediate rewards."),

    ("When Asking for Help, Appeal to People's Self-Interest",
     "Explain how cooperation creates mutual benefits.",
     "When proposing a project, show how it helps "
     "both the team and the organization."),

    ("Pose as a Friend, Work as a Spy",
     "Pay attention, listen carefully, and understand "
     "the environment around you.",
     "Listen to feedback and learn what your colleagues "
     "actually need."),

    ("Crush Your Enemy Totally",
     "Resolve serious conflicts rather than allowing "
     "them to repeatedly resurface.",
     "Address disagreements constructively and establish "
     "clear expectations."),

    ("Use Absence to Increase Respect and Honor",
     "Being constantly available can make your time "
     "seem less valuable.",
     "Protect time for focused work and meaningful "
     "activities."),

    ("Keep Others in Suspended Terror: Cultivate an Air of Unpredictability",
     "Avoid becoming so predictable that people "
     "assume they understand every decision you make.",
     "Remain adaptable when circumstances change."),

    ("Do Not Build Fortresses to Protect Yourself",
     "Isolation limits information, relationships, "
     "and opportunities.",
     "Stay connected to people with different "
     "perspectives."),

    ("Know Who You're Dealing with",
     "Different people respond to different communication "
     "styles and motivations.",
     "Adapt your approach to the person and situation."),

    ("Do Not Commit to Anyone",
     "Maintain independent judgment rather than "
     "blindly following competing interests.",
     "Evaluate decisions based on evidence and values."),

    ("Play a Sucker to Catch a Sucker",
     "Humility and curiosity can encourage others "
     "to share their knowledge.",
     "Ask questions and remain open to learning."),

    ("Use the Surrender Tactic: Transform Weakness into Power",
     "Sometimes stepping back prevents a small conflict "
     "from becoming a larger one.",
     "Choose your battles and negotiate when appropriate."),

    ("Concentrate Your Forces",
     "Focus your energy on the priorities that "
     "produce the greatest results.",
     "Master one programming language before trying "
     "to learn ten simultaneously."),

    ("Play the Perfect Courtier",
     "Practice diplomacy, professionalism, and "
     "awareness of social situations.",
     "Give constructive feedback respectfully."),

    ("Re-Create Yourself",
     "Take responsibility for how you present "
     "yourself and your identity.",
     "Build a portfolio that reflects your skills "
     "and professional goals."),

    ("Keep Your Hands Clean",
     "Take accountability and maintain ethical "
     "standards.",
     "Own your mistakes instead of blaming coworkers."),

    ("Play on People's Need to Believe to Create a Cultlike Following",
     "People are drawn to purpose, belonging, "
     "and meaningful ideas.",
     "Build a community around shared learning "
     "and constructive goals."),

    ("Enter Action with Boldness",
     "Confidence and preparation help you act "
     "decisively.",
     "Apply for an opportunity even when you "
     "are still developing your skills."),

    ("Plan All the Way to the End",
     "Think through consequences and prepare "
     "for obstacles before acting.",
     "Create a roadmap before beginning a large "
     "software project."),

    ("Make Your Accomplishments Seem Effortless",
     "Preparation allows you to present your work "
     "clearly and confidently.",
     "Practice a presentation until you can explain "
     "the subject naturally."),

    ("Control the Options: Get Others to Play with the Cards You Deal",
     "Present clear, reasonable choices instead "
     "of creating unnecessary confusion.",
     "Offer a team two practical solutions to "
     "a technical problem."),

    ("Play to People's Fantasies",
     "Understand what motivates people and "
     "what they hope to achieve.",
     "Connect a project proposal to a meaningful "
     "goal."),

    ("Discover Each Man's Thumbscrew",
     "Understand people's priorities, concerns, "
     "and motivations without exploiting them.",
     "Ask what matters most to a teammate "
     "before proposing a solution."),

    ("Be Royal in Your Own Fashion: Act Like a King to Be Treated Like One",
     "Carry yourself with self-respect and "
     "maintain healthy boundaries.",
     "Communicate confidently without arrogance."),

    ("Master the Art of Timing",
     "Good decisions depend on choosing "
     "the right moment.",
     "Wait until you have sufficient information "
     "before making an important decision."),

    ("Disdain Things You Cannot Have: Ignoring Them Is the Best Revenge",
     "Do not waste your energy obsessing "
     "over every disappointment.",
     "Move forward instead of allowing criticism "
     "to consume your attention."),

    ("Create Compelling Spectacles",
     "Visual demonstrations and memorable "
     "presentations attract attention.",
     "Build a polished demonstration of your "
     "software project."),

    ("Think as You Like, But Behave Like Others",
     "Understand social expectations while "
     "maintaining your individuality.",
     "Be professional and respectful in "
     "different environments."),

    ("Stir Up Waters to Catch Fish",
     "Stay composed when others become emotional. "
     "Avoid letting frustration control your choices.",
     "Pause before responding to an upsetting "
     "message."),

    ("Despise the Free Lunch",
     "Understand the hidden costs of seemingly "
     "free opportunities.",
     "Evaluate the long-term costs of software, "
     "services, and commitments."),

    ("Avoid Stepping into a Great Man's Shoes",
     "Develop your own identity instead of "
     "constantly comparing yourself to others.",
     "Build your own programming style and "
     "professional reputation."),

    ("Strike the Shepherd and the Sheep Will Scatter",
     "Address the root cause of a problem "
     "rather than treating only its symptoms.",
     "Identify the underlying cause of a recurring "
     "technical issue."),

    ("Work on the Hearts and Minds of Others",
     "Understand people and communicate "
     "with empathy.",
     "Listen to what your team values before "
     "trying to persuade them."),

    ("Disarm and Infuriate with the Mirror Effect",
     "Reflection can help people recognize "
     "their own behavior and assumptions.",
     "Reflect someone's concerns back to them "
     "to confirm you understand."),

    ("Preach the Need for Change, but Never Reform Too Much at Once",
     "People generally adapt better to change "
     "when it is introduced thoughtfully.",
     "Introduce improvements gradually instead "
     "of replacing an entire workflow overnight."),

    ("Never Appear Too Perfect",
     "Perfection can create distance. Be "
     "approachable and acknowledge mistakes.",
     "Share lessons learned when discussing "
     "a successful project."),

    ("Know When to Stop After Victory",
     "Recognize when you have achieved your "
     "goal. Overreaching can undo progress.",
     "Finish a project, evaluate its results, "
     "and avoid unnecessary feature creep."),

    ("Assume Formlessness",
     "Remain flexible and adapt to changing "
     "circumstances.",
     "Keep learning new technologies and "
     "adjust your approach when needed.")
]


def clear():
    os.system("clear" if os.name == "posix" else "cls")


def header():
    print(GOLD + BOLD)
    print("=" * 60)
    print("              THE 48 LAWS OF POWER")
    print("                  WISEMAN'S TALES")
    print("=" * 60)
    print(RESET)


def show_law(index):
    title, explanation, example = LAWS[index]

    clear()
    header()

    print(f"{GOLD}LAW {index + 1} OF 48{RESET}")
    print()
    print(f"{BOLD}{WHITE}{title}{RESET}")
    print("-" * 60)

    print(f"\n{GOLD}THE PRINCIPLE{RESET}\n")
    print(textwrap.fill(explanation, width=58))

    print(f"\n{GREEN}REAL-WORLD APPLICATION{RESET}\n")
    print(textwrap.fill(example, width=58))

    print("\n" + "-" * 60)
    print(f"{GRAY}Progress: {index + 1}/48{RESET}")


def search_laws():
    keyword = input("\nSearch for a keyword: ").lower()

    results = [
        (i, law) for i, law in enumerate(LAWS)
        if keyword in law[0].lower()
        or keyword in law[1].lower()
        or keyword in law[2].lower()
    ]

    if not results:
        print(f"\n{RED}No matching laws found.{RESET}")
        return

    print(f"\n{GREEN}SEARCH RESULTS{RESET}\n")

    for i, law in results:
        print(f"{i + 1:02d}. {law[0]}")

    choice = input("\nEnter law number to read (or Enter to return): ")

    if choice.isdigit() and 1 <= int(choice) <= 48:
        show_law(int(choice) - 1)
        input("\nPress Enter to continue...")


def main():
    current = 0

    while True:
        show_law(current)

        print("""
[ N ] Next Law
[ P ] Previous Law
[ J ] Jump to Law
[ R ] Random Law
[ S ] Search Laws
[ L ] List All Laws
[ Q ] Quit
""")

        choice = input("Choose an option: ").lower().strip()

        if choice == "n":
            current = (current + 1) % 48

        elif choice == "p":
            current = (current - 1) % 48

        elif choice == "j":
            number = input("Enter law number (1-48): ")

            if number.isdigit() and 1 <= int(number) <= 48:
                current = int(number) - 1

        elif choice == "r":
            current = random.randrange(48)

        elif choice == "s":
            search_laws()

        elif choice == "l":
            clear()
            header()

            for i, law in enumerate(LAWS):
                print(f"{i + 1:02d}. {law[0]}")

            input("\nPress Enter to return...")

        elif choice == "q":
            clear()
            print(f"\n{GOLD}Knowledge is power. Use it wisely.{RESET}\n")
            break


if __name__ == "__main__":
    main()
