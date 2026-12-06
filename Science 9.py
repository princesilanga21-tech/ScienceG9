import tkinter as tk
from tkinter import messagebox
import random

# SCIENCE 9 - SECOND TERM EXAMINATION
# Topic: Major Ecosystems and Resources in the Philippines

QUESTIONS = [
    ("What is an ecosystem?",
     ["A community of organisms interacting with their environment",
      "A group of animals only", "A place without living things",
      "A collection of rocks"], 0),

    ("Which of the following is a biotic factor?",
     ["Sunlight", "Water", "Grass", "Temperature"], 2),

    ("Which is an abiotic factor?",
     ["Fish", "Trees", "Bacteria", "Soil"], 3),

    ("What is a habitat?",
     ["The natural home of an organism",
      "The food of an organism", "A type of weather",
      "A group of predators"], 0),

    ("Which ecosystem is commonly found along tropical coastlines?",
     ["Desert", "Mangrove forest", "Grassland", "Tundra"], 1),

    ("What is the main function of mangrove roots?",
     ["To produce flowers only", "To help trees float",
      "To anchor trees and trap sediments", "To increase ocean salinity"], 2),

    ("How do mangroves help coastal communities?",
     ["They increase coastal erosion",
      "They protect shorelines from waves and storms",
      "They remove all marine animals", "They prevent rainfall"], 1),

    ("Which animals commonly use mangroves as nursery areas?",
     ["Young fish and crustaceans", "Polar bears",
      "Camels", "Mountain goats"], 0),

    ("What is a major threat to mangrove forests?",
     ["Responsible planting", "Habitat restoration",
      "Coastal development and cutting", "Environmental education"], 2),

    ("What are coral reefs mainly made of?",
     ["Rock crystals", "Coral skeletons",
      "Sand dunes", "Plant roots"], 1),

    ("Corals are classified as which type of organism?",
     ["Mammals", "Fungi", "Reptiles", "Animals"], 3),

    ("What gives many corals their color and helps provide food?",
     ["Zooxanthellae algae", "Earthworms",
      "Moss", "Bacteria in the soil"], 0),

    ("What is coral bleaching?",
     ["The growth of new coral",
      "The loss of algae from coral tissues",
      "The formation of new islands", "The increase of fish populations"], 1),

    ("Which activity can damage coral reefs?",
     ["Marine conservation", "Responsible diving",
      "Destructive fishing", "Reef monitoring"], 2),

    ("Why are coral reefs important?",
     ["They support marine biodiversity",
      "They prevent all ocean currents",
      "They produce freshwater", "They stop all storms"], 0),

    ("What are seagrasses?",
     ["Seaweeds without roots", "Flowering plants living underwater",
      "Small marine animals", "Types of coral"], 1),

    ("Which animal feeds mainly on seagrass?",
     ["Eagle", "Carabao", "Dugong", "Monkey"], 2),

    ("Why are seagrass beds important?",
     ["They provide food and shelter for marine organisms",
      "They increase water pollution", "They destroy coral reefs",
      "They prevent fish reproduction"], 0),

    ("What is a watershed?",
     ["A place where only fish live",
      "An area of land that drains water into a common body of water",
      "A type of mountain animal", "An artificial lake only"], 1),

    ("Why are forests important to watersheds?",
     ["They increase soil erosion",
      "They help absorb and regulate water",
      "They stop all rainfall", "They remove oxygen"], 1),

    ("Which Philippine forest type is known for many dipterocarp trees?",
     ["Tropical rainforest", "Tundra", "Desert", "Temperate grassland"], 0),

    ("What is deforestation?",
     ["Planting trees in open areas",
      "The removal of large areas of forest",
      "Protecting wildlife", "Cleaning rivers"], 1),

    ("What is one effect of deforestation?",
     ["Increased soil erosion", "More forest habitats",
      "Less surface runoff", "More biodiversity in every case"], 0),

    ("Which of these is a renewable resource?",
     ["Coal", "Petroleum", "Solar energy", "Natural gas"], 2),

    ("Which resource is nonrenewable?",
     ["Wind", "Sunlight", "Geothermal energy", "Coal"], 3),

    ("What does biodiversity mean?",
     ["The variety of life in an area",
      "The number of buildings in a city",
      "The amount of rainfall", "The temperature of an ocean"], 0),

    ("What is an endemic species?",
     ["A species found naturally only in a particular area",
      "A species found everywhere",
      "An extinct species", "An animal kept only in zoos"], 0),

    ("Which Philippine animal is endemic to the country?",
     ["Kangaroo", "Philippine tarsier",
      "Polar bear", "African elephant"], 1),

    ("What is overfishing?",
     ["Catching fish faster than populations can replace themselves",
      "Raising fish in ponds", "Protecting fish habitats",
      "Studying marine animals"], 0),

    ("What is the purpose of a Marine Protected Area?",
     ["To allow unlimited fishing",
      "To protect marine habitats and species",
      "To remove coral reefs", "To increase ocean pollution"], 1),

    ("Which is an example of an ecosystem service?",
     ["Flood regulation by wetlands",
      "Plastic production", "Illegal logging",
      "Destruction of habitats"], 0),

    ("What is eutrophication?",
     ["The excessive enrichment of water with nutrients",
      "The natural drying of forests",
      "The movement of ocean tides", "The cooling of mountain air"], 0),

    ("What can excessive fertilizers cause in lakes?",
     ["More oxygen at all times",
      "Algal blooms and reduced oxygen",
      "The disappearance of all nutrients",
      "Instant purification"], 1),

    ("Which action helps reduce plastic pollution?",
     ["Throwing waste into rivers",
      "Burning plastic anywhere",
      "Reducing single-use plastics",
      "Leaving trash on beaches"], 2),

    ("What is ecological succession?",
     ["The gradual change in an ecosystem over time",
      "The sudden disappearance of sunlight",
      "The movement of animals every day",
      "The daily change in temperature"], 0),

    ("What is a producer in a food chain?",
     ["An organism that makes its own food",
      "An animal that hunts other animals",
      "An organism that eats dead matter only",
      "A type of decomposer"], 0),

    ("Which organism is a decomposer?",
     ["Eagle", "Mushroom", "Grass", "Tilapia"], 1),

    ("What happens to energy as it moves through a food chain?",
     ["It increases at every level",
      "It remains exactly the same",
      "Some energy is lost as heat at each level",
      "It disappears before reaching producers"], 2),

    ("Which is an example of a food chain?",
     ["Grass → Grasshopper → Frog → Snake",
      "Snake → Sun → Soil → Grass",
      "Water → Rock → Bird → Sun",
      "Frog → Grass → Eagle → Soil"], 0),

    ("What is a food web?",
     ["A single organism",
      "A network of interconnected food chains",
      "A type of spider habitat only",
      "A group of nonliving things"], 1),

    ("Which ecosystem is commonly found in shallow coastal waters?",
     ["Seagrass bed", "Polar desert", "Tundra", "Alpine meadow"], 0),

    ("What is the role of wetlands?",
     ["They help filter water and provide habitats",
      "They increase desertification",
      "They remove all aquatic life",
      "They prevent plants from growing"], 0),

    ("Which practice supports sustainable fishing?",
     ["Catching juvenile fish", "Using destructive fishing methods",
      "Following fishing regulations", "Fishing in protected areas"], 2),

    ("What is conservation?",
     ["The responsible protection and management of natural resources",
      "Using all resources immediately",
      "Destroying natural habitats",
      "Ignoring endangered species"], 0),

    ("Why should endangered species be protected?",
     ["To maintain biodiversity and ecosystem balance",
      "To make ecosystems less diverse",
      "To remove predators", "To stop natural processes"], 0),

    ("Which activity helps restore forests?",
     ["Illegal logging", "Reforestation",
      "Burning forest areas", "Dumping waste"], 1),

    ("How can communities help protect local ecosystems?",
     ["By joining cleanups and conservation programs",
      "By dumping waste into rivers",
      "By destroying habitats", "By catching protected wildlife"], 0),

    ("What is ecotourism?",
     ["Tourism that supports conservation and responsible travel",
      "Tourism that destroys natural areas",
      "Tourism without environmental rules",
      "Tourism focused only on factories"], 0),

    ("Which resource is commonly used for geothermal energy in the Philippines?",
     ["Heat from inside the Earth", "Ocean plastic",
      "Forest leaves", "Animal bones"], 0),

    ("What is the best way to use natural resources?",
     ["Use them without limits",
      "Use them responsibly and sustainably",
      "Waste them whenever possible",
      "Ignore future generations"], 1),
]


class ScienceExam:
    def __init__(self, root):
        self.root = root
        self.root.title("SCIENCE 9 - SECOND TERM EXAMINATION")
        self.root.geometry("750x570")
        self.root.minsize(600, 450)

        self.time_left = 60 * 60
        self.current = 0
        self.answers = {}
        self.finished = False

        self.questions = []

        for question, choices, correct in QUESTIONS:
            options = list(enumerate(choices))
            random.shuffle(options)

            shuffled_choices = [x[1] for x in options]
            new_correct = [
                i for i, x in enumerate(options)
                if x[0] == correct
            ][0]

            self.questions.append({
                "question": question,
                "choices": shuffled_choices,
                "correct": new_correct
            })

        random.shuffle(self.questions)

        self.build_interface()
        self.show_question()
        self.update_timer()

    def build_interface(self):
        self.root.configure(bg="#f2f4f7")

        title = tk.Label(
            self.root,
            text="SCIENCE 9 - SECOND TERM EXAMINATION",
            font=("Arial", 17, "bold"),
            bg="#f2f4f7",
            fg="#172554"
        )
        title.pack(pady=(15, 3))

        subtitle = tk.Label(
            self.root,
            text="Major Ecosystems and Resources in the Philippines",
            font=("Arial", 10),
            bg="#f2f4f7"
        )
        subtitle.pack()

        self.timer_label = tk.Label(
            self.root,
            text="Time: 60:00",
            font=("Arial", 13, "bold"),
            fg="#b91c1c",
            bg="#f2f4f7"
        )
        self.timer_label.pack(pady=10)

        self.progress_label = tk.Label(
            self.root,
            font=("Arial", 11),
            bg="#f2f4f7"
        )
        self.progress_label.pack()

        self.question_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 14, "bold"),
            wraplength=650,
            justify="left",
            bg="white",
            padx=20,
            pady=20
        )
        self.question_label.pack(
            fill="x", padx=25, pady=15
        )

        self.choice_var = tk.IntVar(value=-1)
        self.choice_buttons = []

        for i in range(4):
            rb = tk.Radiobutton(
                self.root,
                text="",
                variable=self.choice_var,
                value=i,
                font=("Arial", 11),
                wraplength=650,
                justify="left",
                anchor="w",
                bg="#f2f4f7",
                activebackground="#f2f4f7",
                command=self.save_answer
            )
            rb.pack(fill="x", padx=40, pady=5)
            self.choice_buttons.append(rb)

        self.mark_var = tk.BooleanVar(value=False)

        self.mark_button = tk.Checkbutton(
            self.root,
            text="Mark for review",
            variable=self.mark_var,
            command=self.save_mark,
            bg="#f2f4f7",
            font=("Arial", 10)
        )
        self.mark_button.pack(pady=10)

        nav = tk.Frame(self.root, bg="#f2f4f7")
        nav.pack(pady=10)

        tk.Button(
            nav, text="Previous",
            width=12, command=self.previous_question
        ).pack(side="left", padx=5)

        tk.Button(
            nav, text="Next",
            width=12, command=self.next_question
        ).pack(side="left", padx=5)

        tk.Button(
            nav, text="Submit Exam",
            width=14, bg="#b91c1c", fg="white",
            command=self.submit_exam
        ).pack(side="left", padx=5)

    def show_question(self):
        if self.finished:
            return

        q = self.questions[self.current]

        self.progress_label.config(
            text=f"Question {self.current + 1} of {len(self.questions)}"
        )

        self.question_label.config(
            text=q["question"]
        )

        self.choice_var.set(
            self.answers.get(self.current, -1)
        )

        for i, choice in enumerate(q["choices"]):
            self.choice_buttons[i].config(
                text=f"{chr(65+i)}. {choice}"
            )

        self.mark_var.set(
            self.answers.get(("mark", self.current), False)
        )

    def save_answer(self):
        self.answers[self.current] = self.choice_var.get()

    def save_mark(self):
        self.answers[("mark", self.current)] = self.mark_var.get()

    def previous_question(self):
        self.save_answer()
        if self.current > 0:
            self.current -= 1
            self.show_question()

    def next_question(self):
        self.save_answer()
        if self.current < len(self.questions) - 1:
            self.current += 1
            self.show_question()

    def update_timer(self):
        if self.finished:
            return

        minutes = self.time_left // 60
        seconds = self.time_left % 60

        self.timer_label.config(
            text=f"Time Remaining: {minutes:02d}:{seconds:02d}"
        )

        if self.time_left <= 0:
            self.submit_exam(auto=True)
            return

        self.time_left -= 1
        self.root.after(1000, self.update_timer)

    def submit_exam(self, auto=False):
        if self.finished:
            return

        self.save_answer()

        unanswered = sum(
            1 for i in range(len(self.questions))
            if self.answers.get(i, -1) == -1
        )

        if not auto:
            confirm = messagebox.askyesno(
                "Submit Examination",
                f"Unanswered questions: {unanswered}\n\n"
                "Are you sure you want to submit?"
            )

            if not confirm:
                return

        self.finished = True

        score = 0
        for i, q in enumerate(self.questions):
            if self.answers.get(i, -1) == q["correct"]:
                score += 1

        total = len(self.questions)
        percentage = score / total * 100

        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(
            self.root,
            text="EXAMINATION RESULT",
            font=("Arial", 22, "bold"),
            bg="#f2f4f7",
            fg="#172554"
        ).pack(pady=30)

        tk.Label(
            self.root,
            text=f"{score} / {total}",
            font=("Arial", 36, "bold"),
            bg="#f2f4f7"
        ).pack(pady=10)

        tk.Label(
            self.root,
            text=f"Score: {percentage:.1f}%",
            font=("Arial", 17),
            bg="#f2f4f7"
        ).pack(pady=5)

        tk.Label(
            self.root,
            text=f"Unanswered: {unanswered}",
            font=("Arial", 13),
            bg="#f2f4f7"
        ).pack(pady=5)

        tk.Label(
            self.root,
            text="Examination Completed",
            font=("Arial", 13, "bold"),
            fg="#15803d",
            bg="#f2f4f7"
        ).pack(pady=15)

        tk.Button(
            self.root,
            text="Close",
            width=15,
            command=self.root.destroy
        ).pack(pady=15)


if __name__ == "__main__":
    root = tk.Tk()
    app = ScienceExam(root)
    root.mainloop()