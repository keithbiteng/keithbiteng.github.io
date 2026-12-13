# All site text lives here. Edit this file, then run:  python3 src/build.py
# Each project's "name" is a list of (word, filler) pairs. The first letter of each
# word becomes a letter of the acronym. "filler" is a small connector word shown
# before it (like "for") that is not part of the acronym.

SITE = {
    "name": "Keith Biteng",
    "url": "https://keithbiteng.github.io",
    "email": "k.biteng12@gmail.com",
    "linkedin": "https://www.linkedin.com/in/keithbiteng",
    "resume": "resume/Keith_Biteng_resume.pdf",
    "location": "Austin, TX",
}

HOME = {
    "lede": "I design mechanisms and hardware for robots and consumer products, and I like getting a prototype in my hands early.",
    "sub": "Master's student in mechanical engineering at UT Austin, focused on dynamic systems and control (May 2027). Most recently a mechanical engineering intern at Agility Robotics.",
    "projects_intro": "Every project gets a name that says what it is, and the letters spell out how it works. Open one for the design decisions, the numbers, and what broke along the way.",
}

PROJECTS = [
    {
        "slug": "swish",
        "name": [("Servo", ""), ("Whipped", ""), ("IR", ""), ("Sighted", ""), ("Hooper", "")],
        "title": "Autonomous basketball-shooting robot",
        "card": "A robot that homes to its shooting spot, lines up on the hoop with IR sensors, and shoots on its own. I led the mechanical design.",
        "summary": "A fully autonomous robot that finds its shooting spot, aims at the basket, and scores with nobody touching it. Built for a competitive mechatronics course.",
        "context": "Mechatronics course competition",
        "role": "Mechanical design lead: mechanisms, sensor integration, systems",
        "when": "",
        "tools": "MotionGen, 3D printing, Raspberry Pi, Arduino A-Star",
        "lead_img": ("hero.jpg", "SWISH, ready for competition"),
        "sections": [
            ("The problem", [
                "The robot had to find a shooting position by itself, aim, and score again and again with nobody touching it. Every extra motor or sensor was one more thing to control and one more thing that could fail.",
            ]),
            ("Launcher", [
                "A servo-driven six-bar linkage works like a catapult: it lifts the ball, then flicks it toward the hoop. I refined the motion path in MotionGen and sized the linkage with hand calculations around a 40 kg·cm servo.",
                "From there it was print, test, adjust. The shot got repeatable through several rounds of 3D-printed prototypes, not in CAD.",
            ]),
            ("Feeder", [
                "The feeder holds 10 balls and has no motor and no sensor. It's mechanically tied to the launcher's motion, so every shot cycle drops the next ball into place. That took a whole actuator and its control logic out of the robot.",
            ]),
            ("Sensing and control", [
                "A Raspberry Pi runs autonomy and a finite-state machine. An Arduino A-Star handles low-level motor control with PID velocity loops.",
                "One time-of-flight sensor does a 360° scan to home the robot to its shooting position. Three IR sensors take over for final alignment on the basket.",
            ]),
            ("Specs", "SPECS"),
            ("Results", ["TODO: Add numbers here: shot accuracy over N attempts, competition placement, cycle time per shot."]),
            ("What I took away", [
                "• Build the physical prototype early. Motion and failure modes looked different on the bench than in CAD.",
                "• A passive mechanism can beat a motorized one when it removes a whole control problem.",
                "• The robot only worked once the mechanism, sensors, and code were designed around each other.",
            ]),
        ],
        "specs": [
            ("Launcher", "Servo-driven six-bar catapult"),
            ("Servo", "40 kg·cm"),
            ("Magazine", "10 balls, fully passive feed"),
            ("Sensors", "1 time-of-flight, 3 IR"),
            ("Compute", "Raspberry Pi (high level), Arduino A-Star (motors)"),
            ("Control", "Finite-state machine, PID velocity control"),
        ],
        "gallery": [
            ("cad-assembly.jpg", "Top-level CAD assembly"),
            ("catapult-cad.jpg", "Catapult shooting mechanism in CAD"),
            ("catapult-prototype.jpg", "Assembled catapult prototype"),
        ],
    },
    {
        "slug": "climb",
        "name": [("Clamp-to-clamp", ""), ("Locomoting", ""), ("Inchworm", ""), ("Manipulator", ""), ("Beams", "for")],
        "title": "Six-DOF inchworm robot arm",
        "card": "A truss-climbing arm with a gripper on each end. It moves like an inchworm, one grip at a time. Prototype 1 failed and taught me a lot about actuators.",
        "summary": "An inchworm-style arm that moves along trusses by gripping with one end, swinging, and gripping with the other. Either end can also pick things up.",
        "context": "Personal research project",
        "role": "Mechanical design, systems engineering, actuator selection, prototyping",
        "when": "",
        "tools": "CAD, 3D printing, micro servos",
        "lead_img": ("hero.jpg", "Top-level CAD assembly"),
        "sections": [
            ("The idea", [
                "Robots that work on large structures, like trusses in space or on tall towers, need a way to move along them without wheels or a track. An inchworm does it with two grippers and a body in between, so I built that.",
            ]),
            ("Design", [
                "The arm is built from modular 2-DOF joint units for six degrees of freedom in total, with identical grappling end effectors on both ends. Since both ends match, either one can be the anchor and either one can be the hand.",
                "The body is fully 3D printed to keep iterations fast and cheap, and the first prototype runs on low-cost micro servos.",
            ]),
            ("Prototype 1", [
                "The end effectors held the arm's cantilevered body weight, so the gripping concept worked.",
                "The prototype as a whole failed, and the lessons were all about actuators.",
                "TODO: Describe what actually happened: which joint gave out, under what pose, and the torque it needed compared to what the servo delivered.",
            ]),
            ("What I took away", [
                "• Stall torque on a datasheet is not the torque you can use continuously.",
                "• An inchworm carries its own body on every step, so it needs actuators with a very high torque-to-weight ratio.",
                "• Actuator choice ended up setting the limits for the whole system.",
            ]),
            ("Next", ["TODO: Plan for prototype 2 (actuator choice, gearing, weight targets)."]),
        ],
        "specs": [],
        "gallery": [
            ("cad-assembly.jpg", "Top-level CAD assembly"),
            ("prototype-1.jpg", "Assembled prototype 1"),
        ],
    },
    {
        "slug": "strain",
        "name": [("Stepper-driven", ""), ("Tensile", ""), ("Rig", ""), ("Analyzing", "for"), ("In-situ", ""), ("Nanofibers", "")],
        "title": "Micro-tensile tester for biomimetic materials",
        "card": "A compact tensile tester that fits under a microscope and pulls nanofiber samples apart while logging force. Senior capstone; I led the team and owned the CAD.",
        "summary": "A compact tensile tester for biomimetic materials research, small enough to sit under a microscope so samples can be watched while they're pulled.",
        "context": "Senior design capstone, UTRGV",
        "role": "Team lead; full CAD ownership, mechanical design, calculations, prototyping",
        "when": "Jan to Dec 2024",
        "tools": "CAD, NEMA-17 steppers, Arduino, load cell",
        "lead_img": ("hero.jpg", "The finished micro-tensile tester"),
        "sections": [
            ("The problem", [
                "The lab needed stress-strain data on very small biomimetic samples, like nanofiber tissue, while seeing what happens to the sample during the test. Standard tensile machines are far too big to go under a microscope.",
            ]),
            ("Frame", [
                "The frame is HSS (hollow structural section) sized to fit beneath a microscope. The top section comes off for access, and a dovetail runs the wiring.",
            ]),
            ("Actuation and grips", [
                "Two NEMA-17 stepper motors drive 3/8 in lead screws that move guided crossheads, run through A4988 drivers. Modular aluminum grip inserts swap for different sample shapes, and a load cell sits between the grips and the crosshead.",
                "Arduino runs the control, with limit switches for homing and safety.",
            ]),
            ("Specs", "SPECS"),
            ("Testing", [
                "We tested nanofiber tissue samples and logged load and displacement in real time to build stress-strain curves. A full test, from setup to finish, takes about 3 minutes.",
            ]),
            ("What I took away", [
                "• Prototyping early got us to a working design faster than more analysis would have.",
                "• Weekly milestones kept a year-long project from getting away from us.",
                "• As team lead, my job was as much coordinating people as it was doing CAD.",
            ]),
        ],
        "specs": [
            ("Displacement resolution", "10 to 100 µm"),
            ("Actuation", "2 × NEMA-17 steppers, 3/8 in lead screws, A4988 drivers"),
            ("Force sensing", "In-line load cell, real-time acquisition"),
            ("Setup and test time", "About 3 minutes"),
            ("Frame", "HSS, removable top section, dovetail wire routing"),
            ("Safety", "Limit switches for homing and end of travel"),
        ],
        "gallery": [
            ("cad-assembly.jpg", "Top-level CAD assembly"),
            ("components.jpg", "Components laid out and labeled"),
            ("nanofiber-test.jpg", "Nanofiber sample during a test"),
            ("nanofiber-after.jpg", "Nanofiber tissue after the test"),
        ],
    },
    {
        "slug": "unfold",
        "name": [("Ultralight", ""), ("Node-jointed", ""), ("Fold-", ""), ("Out", ""), ("Lunar", ""), ("Deployable", "")],
        "title": "Mockup solar array for NASA's Tall Lunar Tower",
        "card": "A 1/10-scale structural mockup of a deployable solar wing: carbon-fiber tubes, 3D-printed joints, and water-jetted aluminum. NASA Langley internship.",
        "summary": "A structural mockup of a single-wing solar array for the Tall Lunar Tower project, built from carbon-fiber tubes, printed joints, and water-jetted aluminum.",
        "context": "NASA Langley Research Center internship",
        "role": "Mechanical design, prototyping, structural calculations",
        "when": "Summer 2024",
        "tools": "PTC Creo, FDM 3D printing, waterjet",
        "lead_img": ("hero.jpg", "The mockup solar array"),
        "sections": [
            ("The job", [
                "The Tall Lunar Tower team needed a physical mockup of a single-wing solar array to study how the structure would go together and deploy. I owned its mechanical design.",
            ]),
            ("Design", [
                "The wing is a cantilevered frame of carbon-fiber rods and tubes joined by 3D-printed nodes, with low-profile piano hinges so it can fold and deploy. I designed it to keep deflection low and checked stiffness and load margins with hand calculations.",
                "Load-bearing aluminum parts were water-jetted. I made their drawings in Creo and accounted for the waterjet kerf so the parts came out to size.",
            ]),
            ("Joint iterations", [
                "The printed joints went through several rounds. Each one got lighter and easier to print and assemble, using DFMA so the array could be put together quickly and the same way every time. The final print-ready versions are at the end of the gallery below.",
            ]),
            ("Specs", "SPECS"),
            ("What I took away", [
                "• Manufacturing limits should shape the design from day one, not get patched in at the end.",
                "• Cutting weight only counts if the structure still checks out.",
                "• Trying several design variants led to a better final joint than polishing the first one would have.",
            ]),
        ],
        "specs": [
            ("Scale", "1/10, single wing, 5 m × 2 m"),
            ("Structure", "Carbon-fiber rods and tubes, 3D-printed joints"),
            ("Deployment", "Low-profile piano hinges"),
            ("Metal parts", "Water-jetted aluminum, drawings compensate for kerf"),
            ("CAD", "PTC Creo, parts, assemblies, and drawings"),
        ],
        "gallery": [
            ("joint-1.jpg", "Joint iteration"),
            ("joint-2.jpg", "Joint iteration"),
            ("joint-3.jpg", "Joint iteration"),
            ("joint-4.jpg", "Joint iteration"),
            ("joint-5.jpg", "Optimized, print-ready joint"),
            ("joint-6.jpg", "Optimized, print-ready joint"),
        ],
    },
    {
        "slug": "stand",
        "name": [("Staged", ""), ("Telescoping", ""), ("Actuator", ""), ("Normal", "for"), ("Desks", "")],
        "title": "DIY telescoping standing-desk actuator",
        "card": "A multi-stage telescoping screw actuator, almost entirely 3D printed, that lifts a standing desk. Rated for 160 lb across two actuators.",
        "summary": "A low-cost telescoping linear actuator that turns a normal desk into a standing desk, printed almost entirely on a consumer 3D printer.",
        "context": "Personal project",
        "role": "Mechanical design, systems engineering, prototyping, testing",
        "when": "",
        "tools": "SolidWorks, FDM 3D printing, Arduino",
        "lead_img": ("hero.jpg", "The finished telescoping actuator"),
        "sections": [
            ("The problem", [
                "Standing desk frames cost a lot, and regular linear actuators can't give a long stroke without being as long as the stroke itself. I wanted a cheap actuator that collapses short and extends far, and that anyone with a consumer 3D printer could make.",
            ]),
            ("How it works", [
                "A low-power DC motor drives a gear reduction I sized by hand, which turns a custom multi-stage telescoping screw. Each stage threads out of the one before it, so the actuator extends much farther than its collapsed length.",
                "Nearly everything is printed, including the screws, nuts, and alignment features. An Arduino controls the motor.",
                "TODO: Add stroke length, collapsed height, travel speed, and total cost.",
            ]),
            ("Specs", "SPECS"),
            ("Testing", [
                "I checked load capacity under both static and moving loads. Friction and tolerance stack-up across the stages were the main problems, and I worked them down by adjusting tolerances one iteration at a time.",
            ]),
            ("What I took away", [
                "• In a multi-stage mechanism, tolerance stack-up decides how well it runs.",
                "• Friction problems rarely show up in CAD. They show up in the first test.",
                "• Working on a tight budget forced me to really understand the mechanics instead of buying my way out.",
            ]),
        ],
        "specs": [
            ("Load rating", "160 lb total, 80 lb per actuator"),
            ("Drive", "Low-power DC motor with calculated gear reduction"),
            ("Mechanism", "Multi-stage telescoping screw"),
            ("Build", "Nearly fully 3D printed, including screws and nuts"),
            ("Control", "Arduino"),
        ],
        "gallery": [
            ("cad-assembly.jpg", "Top-level CAD assembly"),
            ("cross-section.jpg", "Cross section showing the telescoping screw stages"),
        ],
    },
    {
        "slug": "pounce",
        "name": [("Prey-like", ""), ("Orbiting", ""), ("Unit", ""), ("Natural", "for"), ("Cat", ""), ("Engagement", "")],
        "title": "Redesigned spinning cat toy",
        "card": "A spinning cat toy that now jumps at random, so it moves more like prey. Full product design process, from customer interviews to a phone-controlled prototype.",
        "summary": "A redesign of a mat-style spinning cat toy. The arm now hops over a bump in its track at random speeds, so it moves less like a machine and more like prey.",
        "context": "Product design course, UT Austin",
        "role": "Solo: needfinding, concept selection, mechanism, electronics, prototyping",
        "when": "Fall 2026",
        "tools": "ESP32, BLE, 3D printing, House of Quality, weighted decision matrices",
        "lead_img": ("hero.jpg", "POUNCE prototype"),
        "sections": [
            ("The problem", [
                "Cat owners told me their spinning toys lose the cat's interest fast. The motion is too regular, the battery dies, you have to start it by hand, and the base slides around. I ran 7 interviews, observed 5 owners with the existing toy, and surveyed 31 people, which gave 38 weighted customer needs.",
            ]),
            ("Choosing a direction", [
                "I turned those needs into engineering requirements with a full House of Quality (27 needs by 29 requirements). Weighted decision matrices picked spin plus jump as the movement concept, and a bump in the track as the jump mechanism. That one scored best on reliability, safety, and simplicity.",
            ]),
            ("The prototype", [
                "The arm rides around a track with a single bump. At the pivot is a perpendicular bearing, so when the arm hits the bump it hops up and over. An elastic tip keeps the lure moving after each hop.",
                "A DC motor driven by an ESP32 sets the speed, and I control it from a phone over Bluetooth Low Energy. Firmware changes speed at random so the cat can't predict when the next hop comes. Rubber feet stop the base from sliding.",
            ]),
            ("Next", [
                "The beta plan adds a servo-driven cam for different bump modes, adjustable bump height, measured jump height and trigger speed, a 45 dB noise target, and play tests with more cats and owners.",
            ]),
            ("Full process", ["LINK:pounce/index.html:See the full design portfolio for POUNCE"]),
        ],
        "specs": [],
        "gallery": [
            ("prototype.jpg", "Current prototype: looks-like housing with the iterated jump"),
            ("proof-of-concept.jpg", "Hand-cranked proof of concept for the jump"),
        ],
    },
]

EXPERIENCE = [
    {
        "org": "Agility Robotics", "role": "Mechanical Engineering Intern", "when": "Jun to Aug 2026",
        "points": [
            "Designed and ran IPX2 ingress testing for the robot, including a custom fixture and the test plan.",
            "Found a critical water ingress path during testing and designed an injection-molded, friction-fit plug to seal it.",
            "Designed injection-molded caps, iterating with vendors on DFX and GD&T feedback.",
        ],
    },
    {
        "org": "ASSA ABLOY", "role": "Mechanical Engineering Intern", "when": "Jul to Aug 2025",
        "points": [
            "Designed injection-molded plastic and cast bronze parts using DFM/DFA principles.",
            "Made 2D drawings for those parts with GD&T.",
            "Designed and prototyped an injection-molding tool with manufacturability in mind.",
        ],
    },
    {
        "org": "NASA Langley Research Center", "role": "Engineering Intern, Tall Lunar Tower", "when": "Jun to Aug 2024",
        "points": [
            "Designed and prototyped a structural solar array mockup in PTC Creo (see UNFOLD above).",
            "Drew load-bearing aluminum parts for waterjet cutting, compensating for kerf.",
        ],
    },
    {
        "org": "UTRGV Center for Advanced Manufacturing Innovation and Cyber Systems", "role": "Undergraduate Research Assistant", "when": "Jun 2023 to May 2024",
        "points": [
            "Designed a harmonic drive gearbox for robotics, shaping the flexspline and circular spline tooth profiles for stress and the wave generator for output with low losses, all built for LPBF metal printing.",
            "Researched support-free printing of overhangs in metal powder bed fusion and produced prototypes with 15% less waste material.",
        ],
    },
    {
        "org": "UTRGV", "role": "Makerspace Staff and Peer-Led Team Learning Leader", "when": "Aug 2023 to Dec 2024",
        "points": [
            "Trained students on 3D printers, waterjet, laser cutter, and CNC router.",
            "Led weekly Statics and Mechanics of Solids sessions for 100+ undergraduates.",
        ],
    },
]

SKILLS = [
    ("CAD and drawings", "SolidWorks, PTC Creo, Fusion 360, Onshape, GD&T"),
    ("Design for manufacturing", "Injection molding, casting, DFM/DFA, tolerance stack-up, vendor iteration"),
    ("Prototyping and shop", "FDM and SLA printing, waterjet, mill, lathe, laser cutter, CNC router"),
    ("Mechanisms and analysis", "Linkage synthesis (MotionGen), gear and screw drives, hand calcs, test fixtures and test plans"),
    ("Electronics and code", "C++, Python, Arduino, ESP32, Raspberry Pi, steppers, servos, PID"),
]
