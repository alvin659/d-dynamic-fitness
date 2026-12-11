# New service categories (MMA, fitness, weight loss, group fitness) and the video library.
# Videos are Coach Don's own gym videos from the Drive folder, re-encoded for the web.

# key: (file stem in /videos, title, description, upload date, ISO duration, orientation)
VIDEOS = {
    "fullbody": ("full-body-kettlebell-session-nairobi", "Full body kettlebell session",
                 "Coach Don talks through a full body workout with one kettlebell: squats, presses, hinges and rows, with form cues for every rep.",
                 "2026-11-22", "PT1M41S", "v"),
    "backday": ("back-day-kettlebell-session-nairobi", "Back day kettlebell session",
                "A coached back day: warm-up on the mat, then kettlebell rows and deadlifts with cues on posture, grip and breathing.",
                "2026-11-22", "PT2M16S", "v"),
    "legday": ("leg-day-kettlebell-session-nairobi", "Leg day kettlebell session",
               "A coached leg day: goblet squats, split squats, hinges, step-ups and calf work, explained set by set.",
               "2026-11-22", "PT2M19S", "v"),
    "athletic": ("athletic-legs-workout-nairobi", "Athletic legs workout",
                 "Dumbbell lunges, lateral lunges and jumps for strong, athletic legs, filmed on the gym turf in Nairobi.",
                 "2026-11-15", "PT28S", "v"),
    "pushup": ("dynamic-push-up-challenge-nairobi", "Dynamic push-up challenge",
               "Sets of 12, 10 and 8 push-up variations, both sides. Try it and see how far you get.",
               "2026-11-26", "PT30S", "v"),
    "tricep": ("dynamic-tricep-challenge-nairobi", "Dynamic tricep challenge",
               "A bodyweight tricep challenge: 12, 10 and 8 reps of tricep push-up variations, both sides.",
               "2026-11-26", "PT30S", "v"),
    "martial": ("martial-arts-training-compilation-nairobi", "Martial arts training compilation",
                "Strikes, kicks, knees and footwork from Coach Don's Jeet Kune Do and MMA training in Nairobi.",
                "2026-11-26", "PT1M", "v"),
    "splits": ("splits-flexibility-training-nairobi", "Full splits between two boxes",
               "Coach Don sinks into a full side split between two plyo boxes, showing the hip mobility his kicks rely on.",
               "2026-11-15", "PT25S", "v"),
    "splits_edit": ("splits-edit-flexibility-nairobi", "Splits edit",
                    "A short edit of Coach Don's full splits, the end goal of steady flexibility work.",
                    "2026-11-15", "PT13S", "v"),
    "barbell_squat": ("barbell-squat-strength-foundation-nairobi", "Barbell back squats: a long lasting foundation",
                      "Coach Don works through warm-ups, barbell back squats and dumbbell carries. Heavy compound lifts are the foundation everything else is built on.",
                      "2026-10-19", "PT29S", "v"),
    "pushup_orig": ("push-up-challenge-original-nairobi", "Push-up challenge, original cut",
                    "The first cut of the dynamic push-up challenge: 12, 10 and 8 reps of push-up variations, both sides.",
                    "2026-11-26", "PT30S", "v"),
}

# Each video sits on the category it shows.
VIDEO_FOR = {
    "personal-training": ["fullbody", "backday"],
    "fitness-training": ["backday", "legday"],
    "mma-training": ["martial"],
    "aerobics-cardio": ["athletic"],
    "jeet-kune-do-martial-arts": ["martial"],
    "boxing-kickboxing-fitness": ["martial"],
    "calisthenics-training": ["pushup", "tricep"],
    "weight-loss-training": ["fullbody", "pushup_orig"],
    "strength-conditioning": ["barbell_squat", "legday", "athletic"],
    "group-fitness": ["pushup_orig", "tricep"],
    "online-training": ["fullbody", "legday"],
    "injury-prevention-rehab": ["backday", "splits"],
    "kids-teens-fitness": ["martial"],
    "mobility-flexibility": ["splits", "splits_edit", "legday", "athletic"],
}
# Primary category for each video (used on the Videos page)
VIDEO_CATEGORY = {
    "fullbody": "personal-training", "backday": "fitness-training", "legday": "strength-conditioning",
    "athletic": "strength-conditioning", "pushup": "calisthenics-training", "tricep": "calisthenics-training",
    "martial": "mma-training", "splits": "mobility-flexibility", "splits_edit": "mobility-flexibility",
    "pushup_orig": "group-fitness", "barbell_squat": "strength-conditioning",
}

# Display order of all categories (existing + new)
ORDER = ["personal-training", "online-training", "fitness-training", "mma-training", "aerobics-cardio",
         "jeet-kune-do-martial-arts", "boxing-kickboxing-fitness", "calisthenics-training", "weight-loss-training",
         "strength-conditioning", "injury-prevention-rehab", "group-fitness", "kids-teens-fitness",
         "mobility-flexibility"]

NEW_SERVICES = [
    {
        "slug": "mma-training",
        "name": "MMA Training",
        "short": "MMA Training",
        "kw": "MMA training Nairobi",
        "img": "pads",
        "icon": "glove",
        "blurb": "Mixed martial arts fitness: striking, kicks, clinch basics and fight conditioning, for beginners and enthusiasts.",
        "title": "BEST MMA Training Nairobi | Mixed Martial Arts Classes, MMA Fitness & Striking Coach near me at D Dynamic Fitness",
        "meta": "MMA training in Nairobi with coach Don Michael Ondiro. Learn striking, kicks, defence and fight conditioning in beginner-friendly mixed martial arts sessions.",
        "h1": "MMA Training in Nairobi: Mixed Martial Arts Coaching",
        "intro": [
            "Mixed martial arts brings together the best of striking and grappling into one complete system. It is also a hard, rewarding way to get fit. You build power, stamina, coordination and the confidence that comes from knowing how to handle yourself.",
            "Coach Don Michael Ondiro trains in leisure MMA alongside Jeet Kune Do. His MMA sessions at D Dynamic Fitness focus on practical skills and hard conditioning, delivered in a controlled, beginner-friendly way. You do not need to want to fight in a cage. Most clients train MMA for fitness, self-defence and the challenge.",
        ],
        "sections": [
            ("What MMA training covers", """
<ul>
<li><strong>Stand-up striking:</strong> jab, cross, hooks, uppercuts, elbows and knees.</li>
<li><strong>Kicks:</strong> low kicks, body kicks, front kicks and switch kicks.</li>
<li><strong>Footwork and range:</strong> moving in and out of striking distance safely.</li>
<li><strong>Defence:</strong> slips, blocks, checks and getting off the line of attack.</li>
<li><strong>Clinch and takedown awareness:</strong> basic positions, balance and how to stay on your feet.</li>
<li><strong>Fight conditioning:</strong> round-based intervals that build MMA-specific stamina.</li>
</ul>"""),
            ("Watch: martial arts training", """
<p>Strikes, knees, kicks and footwork from Coach Don's own Jeet Kune Do and MMA training. This is the kind of work every MMA session builds toward, one skill at a time.</p>"""),
            ("MMA training levels", """
<table>
<thead><tr><th>Level</th><th>Focus</th><th>Who it suits</th></tr></thead>
<tbody>
<tr><td>Foundation</td><td>Stance, footwork, basic punches and kicks, conditioning</td><td>Complete beginners and fitness-focused clients</td></tr>
<tr><td>Intermediate</td><td>Combinations, defence, counters, clinch awareness</td><td>Clients with a few months of training</td></tr>
<tr><td>Advanced</td><td>Timing, flow drills, controlled partner work, optional light sparring</td><td>Committed students who want to test their skills</td></tr>
</tbody>
</table>"""),
            ("A typical MMA session", """
<ol>
<li><strong>Warm-up (10 min):</strong> skipping, joint mobility, shadow boxing.</li>
<li><strong>Technique (15 min):</strong> one striking or defensive skill, broken down and drilled.</li>
<li><strong>Pad rounds (15 min):</strong> 3-minute rounds putting the skill together at speed.</li>
<li><strong>Conditioning (10 min):</strong> sprawls, push-up variations, core and carries.</li>
<li><strong>Cool-down (5 min):</strong> stretching for hips, shoulders and neck.</li>
</ol>"""),
            ("Why MMA is a great workout", """
<p>MMA training uses your whole body in every round: legs to drive kicks, hips to generate power, core to link it all and shoulders to keep your guard up. It combines strength, cardio and skill, so sessions never feel like a chore.</p>
<ul>
<li>Burns a large number of calories per session.</li>
<li>Builds functional strength and explosive power.</li>
<li>Improves balance, coordination and reaction time.</li>
<li>Develops mental toughness and discipline.</li>
<li>Gives you practical self-defence skills.</li>
</ul>"""),
            ("Safety first", """
<p>Every session is controlled and supervised. Contact is never forced, and any partner work is introduced gradually with appropriate protective equipment. The goal is to train hard and come back next week, not to get hurt. If you have any injuries, tell your coach before your first session.</p>
<p>Coming back from a knock? Spend a block on <a href="{root}services/injury-prevention-rehab.html">injury prevention and rehabilitation</a> first. MMA pairs naturally with <a href="{root}services/jeet-kune-do-martial-arts.html">Jeet Kune Do</a> for striking efficiency and <a href="{root}services/strength-conditioning.html">strength and conditioning</a> for power. Want striking without the clinch? Try <a href="{root}services/boxing-kickboxing-fitness.html">boxing and kickboxing fitness</a>.</p>"""),
            ("MMA training across Nairobi", """
<p>We coach MMA and martial arts clients across the city, including <a href="{root}areas/parklands.html">Parklands</a> and <a href="{root}areas/kileleshwa.html">Kileleshwa</a>. Students, young professionals and families all train with us, so you will be in good company whatever your level.</p>"""),
        ],
        "faqs": [
            ("Do I have to spar in MMA training?", "No. Sparring is completely optional and only introduced once you have solid basics and want it. Many clients train MMA purely for fitness and self-defence."),
            ("Is MMA training suitable for beginners?", "Yes. Foundation sessions start with stance, footwork and basic strikes, scaled to your fitness level."),
            ("What equipment do I need for MMA?", "Start with comfortable clothes, hand wraps and a water bottle. MMA gloves, shin guards and a mouthguard are recommended as you progress. We will advise what to buy."),
            ("What is the difference between MMA and Jeet Kune Do?", "Jeet Kune Do is a martial art philosophy focused on efficient, direct striking. MMA is a broader sport combining striking with clinch and ground skills. Coach Don trains both and blends their best ideas."),
            ("Can women and teenagers train MMA?", "Yes. Sessions are adapted for every age and level, with a strong focus on technique, control and safety."),
        ],
    },
    {
        "slug": "fitness-training",
        "name": "Fitness & Weight Training",
        "short": "Fitness Training",
        "kw": "fitness trainer Nairobi",
        "img": "core",
        "icon": "dumbbell",
        "blurb": "Get fitter and stronger with free weights, machines and structured programmes for muscle and strength.",
        "title": "BEST Fitness Trainer Nairobi | Weight Training, Muscle Building & Fitness Programmes near me at D Dynamic Fitness",
        "meta": "Fitness and weight training coach in Nairobi. Learn proper lifting technique, build muscle and get stronger with a structured programme.",
        "h1": "Fitness Trainer in Nairobi: Weight Training & Muscle Building",
        "intro": [
            "Training in a gym without a plan wastes your membership. Machines you are not sure how to use, a crowded free-weights area and random workouts that never seem to change anything. Fitness training with D Dynamic Fitness fixes that.",
            "Coach Don Michael Ondiro teaches you how to train properly: the right exercises, the right technique and a programme that progresses every week. You will know what you did in every session and why.",
        ],
        "sections": [
            ("What fitness training includes", """
<ul>
<li><strong>Gym orientation:</strong> how to use free weights, cables and machines safely.</li>
<li><strong>Technique coaching</strong> on the key lifts: squat, deadlift, bench press, overhead press, rows and pull-ups.</li>
<li><strong>A written programme</strong> with sets, reps and weights that progress each week.</li>
<li><strong>Muscle-building principles:</strong> volume, intensity, tempo and recovery explained simply.</li>
<li><strong>Gym etiquette and confidence:</strong> so the weights room never feels intimidating again.</li>
</ul>"""),
            ("Watch: back day and leg day", """
<p>Two full coached sessions with one kettlebell. Don explains every exercise as he goes: set-up, posture, breathing and the mistakes to avoid. It is exactly how he coaches clients one-on-one.</p>"""),
            ("A sample 4-day training split", """
<table>
<thead><tr><th>Day</th><th>Focus</th><th>Example exercises</th></tr></thead>
<tbody>
<tr><td>Monday</td><td>Upper body push</td><td>Bench press, overhead press, dips, triceps work</td></tr>
<tr><td>Tuesday</td><td>Lower body</td><td>Squats, Romanian deadlifts, lunges, calf raises</td></tr>
<tr><td>Thursday</td><td>Upper body pull</td><td>Pull-ups, rows, face pulls, biceps work</td></tr>
<tr><td>Friday</td><td>Full body and conditioning</td><td>Deadlifts, push-up variations, carries, intervals</td></tr>
</tbody>
</table>
<p>Your programme is built around how many days you can train. Two or three full-body sessions a week work very well for most people.</p>"""),
            ("How progressive overload works", """
<p>Muscles grow and get stronger when they are asked to do a little more over time. That is progressive overload, and it is the single most important principle in fitness training. Your programme builds it in through:</p>
<ol>
<li>Adding a small amount of weight when you hit your target reps.</li>
<li>Adding reps or sets at the same weight.</li>
<li>Improving technique, range of motion and control.</li>
<li>Reducing rest periods for conditioning blocks.</li>
</ol>
<p>Every session is logged, so you can see your numbers climb week after week.</p>"""),
            ("Common training mistakes we fix", """
<ul>
<li><strong>Ego lifting:</strong> too much weight, poor form, high injury risk.</li>
<li><strong>Program hopping:</strong> changing workouts every week so nothing progresses.</li>
<li><strong>Skipping legs:</strong> leg training builds overall strength and burns more energy.</li>
<li><strong>No warm-up:</strong> a few minutes of preparation makes every set safer and stronger.</li>
<li><strong>Not eating enough protein</strong> to recover and build muscle.</li>
</ul>"""),
            ("Gym training plus the rest of your week", """
<p>Cannot always make a session? <a href="{root}services/online-training.html">Online training</a> gives you the same programme to follow on your own. Fitness training also combines well with <a href="{root}services/calisthenics-training.html">calisthenics</a> for relative strength, <a href="{root}services/mobility-flexibility.html">mobility training</a> to lift in better positions, or <a href="{root}services/weight-loss-training.html">weight loss coaching</a> if fat loss is your main goal. We train fitness clients across Nairobi, including <a href="{root}areas/westlands.html">Westlands</a> and <a href="{root}areas/kilimani.html">Kilimani</a>.</p>"""),
            ("Checklist for your first session", """
<ul class="ticks">
<li>Comfortable training clothes and supportive trainers</li>
<li>Water bottle and a small towel</li>
<li>A light meal one to two hours before</li>
<li>Your goals, and any injuries or health conditions to discuss</li>
<li>Your gym membership details, if training at a commercial gym</li>
</ul>"""),
        ],
        "faqs": [
            ("Do I need a gym membership to train with you?", "It depends on where you want to train. Message on WhatsApp with your location and we will advise the best set-up for gym-based sessions."),
            ("How long does it take to build muscle?", "Most beginners notice strength gains within a few weeks and visible muscle changes within two to three months of consistent training and good nutrition."),
            ("Will lifting weights make women bulky?", "No. Weight training helps women build strength and a toned shape. Getting bulky takes years of very specific training and eating."),
            ("Can you write me a fitness programme to follow on my own?", "Yes. Programmes can combine a few coached sessions with workouts you do on your own, with regular check-ins to adjust the plan."),
        ],
    },
    {
        "slug": "weight-loss-training",
        "name": "Weight Loss & Fat Loss Training",
        "short": "Weight Loss Training",
        "kw": "weight loss trainer Nairobi",
        "img": "rooftop",
        "icon": "flame",
        "blurb": "A realistic fat loss plan: coached training, daily movement and simple nutrition built around Kenyan food.",
        "title": "BEST Weight Loss Trainer Nairobi | Fat Loss Programmes, Body Transformation & Fitness Coaching near me at D Dynamic Fitness",
        "meta": "Weight loss personal trainer in Nairobi. Lose fat and keep it off with coached workouts, simple nutrition guidance and weekly accountability.",
        "h1": "Weight Loss Trainer in Nairobi: Fat Loss Coaching",
        "intro": [
            "Losing weight is hard to keep up. Crash diets, endless cardio and 30-day challenges might move the scale for a while, but most people end up back where they started. Lasting fat loss needs a plan you can keep up.",
            "Weight loss coaching at D Dynamic Fitness combines three things: strength-based training that protects your muscle, daily movement that adds up, and simple nutrition built around the food you already eat. Coach Don Michael Ondiro keeps you accountable every week, so progress keeps coming.",
        ],
        "sections": [
            ("The three pillars of fat loss", """
<table>
<thead><tr><th>Pillar</th><th>What it means</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Training</td><td>Two to four strength and conditioning sessions a week</td><td>Keeps muscle while you lose fat, so you look toned</td></tr>
<tr><td>Movement</td><td>Daily steps, walking and active hobbies</td><td>Burns more energy across the week than workouts alone</td></tr>
<tr><td>Nutrition</td><td>A modest calorie deficit with plenty of protein</td><td>Fat loss happens in the kitchen. Training makes it look good.</td></tr>
</tbody>
</table>"""),
            ("Watch: a full body kettlebell session", """
<p>One kettlebell, one plan, every major muscle. Full body sessions like this burn a lot of energy and keep your muscle while you lose fat, which is why they sit at the centre of every weight loss programme.</p>"""),
            ("What a weight loss programme looks like", """
<ol>
<li><strong>Starting point:</strong> measurements, photos, current habits and a realistic goal.</li>
<li><strong>Training plan:</strong> full-body strength sessions with conditioning finishers.</li>
<li><strong>Step target:</strong> a daily movement goal that increases gradually.</li>
<li><strong>Nutrition basics:</strong> portion guidance, protein targets and simple swaps.</li>
<li><strong>Weekly check-ins:</strong> adjust the plan based on your results.</li>
</ol>"""),
            ("Eating for fat loss in Kenya", """
<p>You do not need to give up ugali or chapati to lose weight. You need to know how much fits your goal and what to pair it with. Simple rules most clients follow:</p>
<ul>
<li>Fill half your plate with vegetables such as sukuma, cabbage, spinach or a kachumbari salad.</li>
<li>Add a palm-sized portion of protein: beans, ndengu, eggs, fish, chicken or lean beef.</li>
<li>Keep starches like ugali, rice, chapati and potatoes to a fist-sized portion.</li>
<li>Cut back on sugary tea, sodas and juices. They add up quickly.</li>
<li>Go easy on fried foods and choose grilled or boiled where possible.</li>
<li>Drink water through the day.</li>
</ul>"""),
            ("Why strength training beats endless cardio", """
<p>Cardio burns energy while you do it. Strength training builds and keeps muscle, which shapes your body as fat comes off and supports a healthy metabolism. The best fat loss programmes use both, with strength as the foundation and conditioning such as <a href="{root}services/boxing-kickboxing-fitness.html">boxing pad rounds</a> or circuits on top.</p>"""),
            ("Staying on track", """
<ul class="ticks">
<li>Aim for steady progress of around 0.5 to 1 kg a week, not dramatic drops.</li>
<li>Track waist measurements and photos, as well as the scale.</li>
<li>Plan for weekends, weddings and celebrations. They are part of life.</li>
<li>Sleep well, because poor sleep increases hunger and cravings.</li>
<li>Focus on habits you can keep for years, not weeks.</li>
</ul>
<p>Not in Nairobi, or travelling often? <a href="{root}services/online-training.html">Online coaching</a> runs the same plan with weekly check-ins. Weight loss clients often combine this programme with <a href="{root}services/personal-training.html">one-on-one personal training</a> or <a href="{root}services/group-fitness.html">group and partner sessions</a>. We coach clients across Nairobi, including <a href="{root}areas/lavington.html">Lavington</a> and <a href="{root}areas/kilimani.html">Kilimani</a>.</p>"""),
        ],
        "faqs": [
            ("How fast can I lose weight?", "A healthy, sustainable rate for most people is around 0.5 to 1 kg per week. Faster loss is usually water and muscle, and tends to come back."),
            ("Do I have to stop eating ugali and chapati?", "No. You learn portion sizes that fit your goal and pair starches with protein and vegetables."),
            ("Will I need supplements?", "No. Supplements are optional. Real food, good sleep and consistent training do the heavy lifting."),
            ("Can I lose belly fat specifically?", "You can't spot-reduce fat, but overall fat loss through training and nutrition will reduce belly fat over time."),
        ],
    },
    {
        "slug": "group-fitness",
        "name": "Group & Partner Fitness Classes",
        "short": "Group Fitness",
        "kw": "group fitness classes Nairobi",
        "img": "partner",
        "icon": "group",
        "blurb": "Train with friends, family or colleagues: fun, coached small-group sessions that share the cost and the motivation.",
        "title": "BEST Group Fitness Classes Nairobi | Partner Training, Small Group & Corporate Fitness Sessions near me at D Dynamic Fitness",
        "meta": "Small-group, partner and corporate fitness sessions in Nairobi. Train with friends or colleagues, share the cost and stay motivated.",
        "h1": "Group Fitness Classes in Nairobi: Partner & Small-Group Training",
        "intro": [
            "Training with other people helps. A partner or small group makes sessions more fun, keeps everyone accountable and makes professional coaching more affordable. You push a little harder when someone next to you is pushing too.",
            "D Dynamic Fitness runs coached partner and small-group sessions for friends, couples, families and teams. Coach Don Michael Ondiro keeps the group moving with challenges, circuits and pad work, while still adjusting every exercise to each person's level.",
        ],
        "sections": [
            ("Group training options", """
<table>
<thead><tr><th>Format</th><th>Group size</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>Partner training</td><td>2 people</td><td>Couples, friends and training buddies</td></tr>
<tr><td>Small group</td><td>3 to 6 people</td><td>Friends, neighbours and families</td></tr>
<tr><td>Corporate fitness</td><td>By arrangement</td><td>Office teams and wellness programmes</td></tr>
<tr><td>Youth martial arts groups</td><td>By arrangement</td><td>Teenagers and children learning discipline and fitness</td></tr>
</tbody>
</table>"""),
            ("Watch: the push-up challenge", """
<p>Group sessions often finish with a challenge like this one: 12, 10 and 8 reps of push-up variations, both sides. Competitive, hard work and more fun with a partner. Tag the person you would try it with.</p>"""),
            ("What a group session looks like", """
<ol>
<li><strong>Team warm-up:</strong> movement games and mobility to get everyone going.</li>
<li><strong>Skill block:</strong> learning a lift, a calisthenics progression or a striking combination.</li>
<li><strong>Circuit or pad rounds:</strong> stations or partner drills with work-and-rest intervals.</li>
<li><strong>Challenge finisher:</strong> a partner or team challenge to end on a high.</li>
<li><strong>Cool-down:</strong> stretching and a quick chat about the week ahead.</li>
</ol>"""),
            ("Benefits of training together", """
<ul>
<li><strong>Lower cost per person</strong> than one-on-one coaching.</li>
<li><strong>Built-in accountability:</strong> it is harder to skip when your friends are waiting.</li>
<li><strong>More fun:</strong> challenges and team drills make the hour fly by.</li>
<li><strong>Still personal:</strong> every exercise is scaled for each person's level.</li>
<li><strong>Community:</strong> many clients make new training friends.</li>
</ul>"""),
            ("Corporate fitness and team building", """
<p>Healthy, energised teams work better. D Dynamic Fitness can run regular staff fitness sessions or one-off team-building workouts for Nairobi companies, built around boxing fitness, bodyweight circuits and partner challenges that anyone can join. Contact us on WhatsApp to discuss your team's needs.</p>"""),
            ("Mix and match", """
<p>Group sessions can focus on <a href="{root}services/calisthenics-training.html">calisthenics</a>, <a href="{root}services/boxing-kickboxing-fitness.html">boxing fitness</a>, <a href="{root}services/mma-training.html">MMA conditioning</a> or general <a href="{root}services/weight-loss-training.html">fat loss</a>. Popular with groups in <a href="{root}areas/parklands.html">Parklands</a> and <a href="{root}areas/karen.html">Karen</a>.</p>"""),
        ],
        "faqs": [
            ("How many people can join a group session?", "Small groups are usually 3 to 6 people so everyone still gets coaching attention. Larger corporate sessions can be arranged."),
            ("Can people with different fitness levels train together?", "Yes. Every exercise has easier and harder versions, so beginners and experienced clients can train side by side."),
            ("Do you run corporate wellness sessions?", "Yes, by arrangement. Message on WhatsApp with your team size, location and goals."),
            ("Is group training cheaper than personal training?", "Yes. The cost is shared, which makes coached training more affordable per person."),
        ],
    },
    {
        "slug": "aerobics-cardio",
        "name": "Aerobics & Cardio Fitness Classes",
        "short": "Aerobics & Cardio",
        "kw": "aerobics classes Nairobi",
        "img": "shadow",
        "icon": "heart",
        "blurb": "High-energy aerobics, HIIT and cardio-boxing sessions to boost stamina, burn calories and lift your mood.",
        "title": "BEST Aerobics Classes Nairobi | Cardio Fitness, HIIT, Step & Cardio Boxing Workouts near me at D Dynamic Fitness",
        "meta": "Aerobics and cardio fitness classes in Nairobi. HIIT, cardio boxing and aerobic circuits to build stamina and burn fat, coached by Don Michael Ondiro.",
        "h1": "Aerobics Classes in Nairobi: Cardio & HIIT Fitness",
        "intro": [
            "Aerobics is one of the most popular ways to get fit in Nairobi. Upbeat, energetic cardio sessions strengthen your heart and lungs, burn a lot of energy and leave you feeling great. They are also more fun than a treadmill.",
            "D Dynamic Fitness aerobics and cardio sessions blend classic aerobic movement with HIIT intervals, bodyweight circuits and cardio boxing inspired by Coach Don Michael Ondiro's martial arts background. Every session is scaled to your fitness, so beginners and regulars can train side by side.",
        ],
        "sections": [
            ("Types of cardio sessions", """
<table>
<thead><tr><th>Session</th><th>What it involves</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>Aerobic circuits</td><td>Continuous rhythmic movement: steps, jacks, knee drives, lunges</td><td>Building stamina and a fitness base</td></tr>
<tr><td>HIIT</td><td>Short hard intervals with rest: sprints, burpees, squat jumps</td><td>Burning maximum energy in less time</td></tr>
<tr><td>Cardio boxing</td><td>Shadow boxing, punch combos and kicks to the beat</td><td>Fun, stress relief and coordination</td></tr>
<tr><td>Low-impact cardio</td><td>Joint-friendly movements without jumping</td><td>Beginners, older adults and heavier clients</td></tr>
</tbody>
</table>"""),
            ("Watch: athletic legs", """
<p>Lunges, lateral lunges and jumps, back to back. Your heart rate climbs within a minute and your legs get stronger at the same time. Cardio sessions mix drills like these with intervals and circuits.</p>"""),
            ("Benefits of aerobics and cardio training", """
<ul>
<li><strong>Stronger heart and lungs</strong> and better everyday stamina.</li>
<li><strong>Fat loss support</strong> through high energy burn.</li>
<li><strong>Better mood and lower stress</strong>, thanks to the endorphin rush.</li>
<li><strong>Improved coordination</strong> from rhythmic and boxing movements.</li>
<li><strong>Better sleep</strong> and more energy through the day.</li>
</ul>"""),
            ("A typical 45-minute aerobics session", """
<ol>
<li><strong>Warm-up (7 min):</strong> marching, arm circles and light rhythmic moves.</li>
<li><strong>Aerobic block (15 min):</strong> continuous combinations building in intensity.</li>
<li><strong>Cardio boxing (10 min):</strong> jabs, crosses, hooks and kicks in rounds.</li>
<li><strong>HIIT finisher (8 min):</strong> short intervals scaled to your level.</li>
<li><strong>Cool-down (5 min):</strong> slow walking and stretching.</li>
</ol>"""),
            ("Aerobics for every level", """
<p>Every movement has an easier and a harder option. Beginners start with low-impact versions and longer rests; regulars add jumps, speed and shorter rests. If you are new to exercise or managing a health condition, tell your coach so the session can be adjusted. For best results, combine cardio with <a href="{root}services/fitness-training.html">fitness and weight training</a> to keep muscle while you burn fat.</p>"""),
            ("Group aerobics and cardio", """
<p>Cardio needs almost no equipment, which makes it one of the easiest things to run as <a href="{root}services/online-training.html">online training</a>. It also works brilliantly in a group: the energy is contagious. Ask about <a href="{root}services/group-fitness.html">group and partner sessions</a> for friends, church groups or office teams. Aimed at fat loss? See our <a href="{root}services/weight-loss-training.html">weight loss programme</a>. We run cardio sessions for clients across Nairobi, including <a href="{root}areas/kilimani.html">Kilimani</a> and <a href="{root}areas/westlands.html">Westlands</a>.</p>"""),
            ("Tips for your first aerobics class", """
<ul class="ticks">
<li>Wear supportive trainers with good cushioning.</li>
<li>Bring plenty of water. You will sweat.</li>
<li>Eat lightly one to two hours before.</li>
<li>Go at your own pace and take the low-impact option when you need it.</li>
<li>Come back consistently. Stamina builds fast with regular sessions.</li>
</ul>"""),
        ],
        "faqs": [
            ("Are aerobics classes good for weight loss?", "Yes. Aerobics and HIIT burn a lot of energy and, combined with sensible eating and some strength training, are very effective for fat loss."),
            ("I'm not coordinated. Can I still do aerobics?", "Absolutely. Moves are taught step by step and kept simple. Coordination improves quickly with practice."),
            ("Is there a low-impact option?", "Yes. Every session includes joint-friendly alternatives without jumping."),
            ("How often should I do cardio?", "Two to four cardio sessions a week alongside strength training works well for most people."),
        ],
    },
    {
        "slug": "kids-teens-fitness",
        "name": "Kids & Teens Fitness and Martial Arts",
        "short": "Kids & Teens Fitness",
        "kw": "kids martial arts Nairobi",
        "img": "kick",
        "icon": "kids",
        "blurb": "Fun, safe fitness and martial arts sessions that build confidence, discipline and coordination in young people.",
        "title": "BEST Kids Martial Arts & Fitness Classes Nairobi | Teen Self-Defence, Sports Fitness & Confidence Training near me at D Dynamic Fitness",
        "meta": "Kids and teens fitness and martial arts in Nairobi. Safe, fun sessions that build confidence, discipline, coordination and self-defence skills with coach Don.",
        "h1": "Kids & Teens Martial Arts and Fitness in Nairobi",
        "intro": [
            "Children and teenagers today spend more time sitting than ever, between school, homework and screens. Fitness and martial arts training gets them moving, builds real confidence and teaches lessons in discipline and respect that carry into every part of life.",
            "D Dynamic Fitness offers age-appropriate sessions for young people, drawing on Coach Don Michael Ondiro's Jeet Kune Do, calisthenics and coaching background. Sessions are fun, safe and structured, with a strong focus on control, good character and age-appropriate effort.",
        ],
        "sections": [
            ("What young people learn", """
<ul>
<li><strong>Martial arts basics:</strong> stance, footwork, strikes and kicks on pads, never on each other without supervision.</li>
<li><strong>Self-defence awareness:</strong> staying safe, avoiding trouble and confident body language.</li>
<li><strong>Bodyweight fitness:</strong> push-ups, squats, jumping and core work through games and challenges.</li>
<li><strong>Coordination and agility:</strong> balance, reaction drills and ladder work.</li>
<li><strong>Discipline and respect:</strong> listening, focus, effort and good sportsmanship.</li>
</ul>"""),
            ("Sessions by age group", """
<table>
<thead><tr><th>Age</th><th>Focus</th></tr></thead>
<tbody>
<tr><td>Younger children</td><td>Movement games, balance, coordination, basic strikes on pads, listening skills</td></tr>
<tr><td>Pre-teens</td><td>Martial arts technique, bodyweight strength, agility, confidence</td></tr>
<tr><td>Teenagers</td><td>Jeet Kune Do and boxing skills, sports conditioning, self-defence, healthy habits</td></tr>
</tbody>
</table>
<p>Exact groupings depend on the children's ages and experience. Ask on WhatsApp for current options.</p>"""),
            ("Benefits for children and teens", """
<ul>
<li>Higher self-confidence and self-esteem.</li>
<li>Better focus, which often helps at school.</li>
<li>Healthy outlet for energy and stress.</li>
<li>Stronger bodies and better coordination for every sport.</li>
<li>Practical safety skills and awareness.</li>
<li>Positive role model and structure.</li>
</ul>"""),
            ("Sports fitness for young athletes", """
<p>Teenagers playing football, rugby, basketball or athletics at school benefit hugely from learning to move, land and lift correctly, and from <a href="{root}services/injury-prevention-rehab.html">injury prevention work</a> before a growing body picks up a long-term problem. Age-appropriate <a href="{root}services/strength-conditioning.html">strength and conditioning</a> focuses on technique, bodyweight skills and injury prevention before heavy loads.</p>"""),
            ("Safety and supervision", """
<p>Safety comes first in every session. Contact is controlled and supervised, equipment is age-appropriate, and parents are welcome to discuss any concerns. Sessions can be private, sibling or small-group, popular with families in <a href="{root}areas/kileleshwa.html">Kileleshwa</a> and <a href="{root}areas/lavington.html">Lavington</a>. Adults can join too in our <a href="{root}services/jeet-kune-do-martial-arts.html">Jeet Kune Do</a> and <a href="{root}services/group-fitness.html">family group sessions</a>.</p>"""),
        ],
        "faqs": [
            ("What age can my child start?", "It depends on the child. Message on WhatsApp with your child's age and we will recommend the right format."),
            ("Will martial arts make my child aggressive?", "No. Good martial arts training teaches control, respect and avoiding conflict. Most parents notice their children become calmer and more confident."),
            ("Can siblings train together?", "Yes. Sibling and small family-group sessions are available by arrangement."),
            ("Can parents watch?", "Yes. Parents are welcome, and we are happy to talk through progress after sessions."),
        ],
    },
    {
        "slug": "online-training",
        "name": "Online Personal Training",
        "short": "Online Training",
        "kw": "online personal trainer Nairobi",
        "img": "coach",
        "icon": "laptop",
        "blurb": "Coached programmes, video form checks and weekly check-ins, wherever you are in the world.",
        "title": "BEST Online Personal Trainer Nairobi | Virtual Coaching, Remote Programmes & Video Form Checks near me at D Dynamic Fitness",
        "meta": "Online personal training with Nairobi coach Don Ondiro. A programme built for your goal and equipment, video form checks and weekly check-ins.",
        "h1": "Online Personal Training with a Nairobi Coach",
        "intro": [
            "Not everyone can get to a session in person. Some clients travel for work, some have moved abroad, and some train at home or in a building gym with two machines and a bench. None of that has to stop your progress.",
            "Online training gives you the same coaching without the commute. You get a programme built around your goal and the equipment you actually have, video form checks so Coach Don can see how you move, and a plan that changes as you get stronger.",
        ],
        "sections": [
            ("How online training works", """
<ol>
<li><strong>Intake call:</strong> your goal, your training history, any injuries, how many days you can train and what equipment you can reach.</li>
<li><strong>Your programme:</strong> written out exercise by exercise, with sets, reps and the weight or progression to aim for.</li>
<li><strong>You train:</strong> on your own schedule, following the plan.</li>
<li><strong>Form checks:</strong> film a set on your phone and send it over. Don tells you what to fix.</li>
<li><strong>Weekly check-in:</strong> what went well, what hurt, what to change. The next week is adjusted from your answers.</li>
</ol>"""),
            ("What you get", """
<ul>
<li><strong>A written programme</strong> that progresses week by week, not a generic PDF.</li>
<li><strong>Exercise guidance</strong> so you know how each movement should feel, not just what it is called.</li>
<li><strong>Video form checks</strong> on the lifts that matter most.</li>
<li><strong>Weekly check-ins</strong> on WhatsApp to keep you accountable.</li>
<li><strong>Simple nutrition guidance</strong> built around the food available where you live.</li>
<li><strong>Programme changes</strong> when travel, work or a niggle gets in the way.</li>
</ul>"""),
            ("Train with what you have", """
<p>Your programme is written for your actual set-up, not an imaginary gym. Tell Don what you can reach and he builds around it.</p>
<table>
<thead><tr><th>What you have</th><th>What we can build</th></tr></thead>
<tbody>
<tr><td>Nothing but floor space</td><td>Calisthenics, mobility, conditioning, martial arts drills</td></tr>
<tr><td>A pull-up bar and bands</td><td>Full upper body strength and skill progressions</td></tr>
<tr><td>One kettlebell or a pair of dumbbells</td><td>Complete full body strength programmes</td></tr>
<tr><td>A commercial gym</td><td>Barbell strength, machines, full performance training</td></tr>
</tbody>
</table>"""),
            ("Who online training suits", """
<ul>
<li>Clients who travel for work and keep losing their routine.</li>
<li>Kenyans living abroad who want a coach who understands them.</li>
<li>People training in a small apartment or building gym.</li>
<li>Shift workers who cannot commit to a fixed session time.</li>
<li>In-person clients who want a plan for the days between sessions.</li>
</ul>
<p>Based in the city and able to meet? <a href="{root}services/personal-training.html">One-on-one personal training</a> is still the fastest way to learn technique. Many clients do both: a session in person, then online coaching for the rest of the week.</p>"""),
            ("Why form checks matter", """
<p>The biggest risk with training alone is drilling a bad pattern until it becomes a habit, or an injury. A ten second clip of your squat or your deadlift tells a coach almost everything: where your weight sits, whether your back holds position, whether you are rushing the lowering phase.</p>
<p>Send the clip, get the fix, retrain the pattern. It is the closest thing to having Don standing next to you.</p>"""),
            ("Online or in person", """
<table>
<thead><tr><th></th><th>Online</th><th>In person</th></tr></thead>
<tbody>
<tr><td>Best for</td><td>Consistency, flexibility, travel</td><td>Technique, accountability, intensity</td></tr>
<tr><td>Schedule</td><td>Train whenever suits you</td><td>Booked session times</td></tr>
<tr><td>Coaching</td><td>Written plan plus video feedback</td><td>Live correction every rep</td></tr>
<tr><td>Location</td><td>Anywhere in the world</td><td>Across <a href="{root}areas/index.html">Nairobi</a></td></tr>
</tbody>
</table>"""),
        ],
        "faqs": [
            ("Can I train online if I live outside Kenya?", "Yes. Online clients train from anywhere. Check-ins happen on WhatsApp, so the time difference is not a problem."),
            ("What equipment do I need for online training?", "Whatever you have. Programmes are written around your set-up, and a complete plan can be built with no equipment at all."),
            ("How do we stay in touch?", "WhatsApp for your programme, form check clips and weekly check-ins."),
            ("How much does online training cost?", "It depends on how closely you want to be coached. Message D Dynamic Fitness on WhatsApp for current online rates."),
            ("Can I switch between online and in person?", "Yes. Many Nairobi clients train in person once or twice a week and follow the online plan the rest of the week."),
        ],
    },
    {
        "slug": "injury-prevention-rehab",
        "name": "Injury Prevention & Rehabilitation Training",
        "short": "Injury Prevention",
        "kw": "injury rehabilitation training Nairobi",
        "img": "backext",
        "icon": "shield",
        "blurb": "Train around old injuries, rebuild strength safely and stop the same problem coming back.",
        "title": "BEST Injury Prevention & Rehabilitation Training Nairobi | Return to Training Safely After Injury near me at D Dynamic Fitness",
        "meta": "Injury prevention and rehabilitation training in Nairobi. Rebuild strength safely after injury and stop the same problem coming back.",
        "h1": "Injury Prevention & Rehabilitation Training in Nairobi",
        "intro": [
            "Injuries are the most common reason people stop training. A back that goes once a year, a knee that complains on stairs, a shoulder that will not go overhead any more. Most people either push through and make it worse, or stop altogether and lose everything they built.",
            "There is a middle path. Coach Don Michael Ondiro is a certified fitness and performance coach, not a physiotherapist or a doctor. He does not diagnose or treat injuries. What he does is build the strength, mobility and movement quality around the problem, following whatever your physio or doctor has already told you.",
        ],
        "sections": [
            ("Who this is for", """
<ul>
<li>You have been discharged by a physio and do not know what to do next.</li>
<li>An old injury flares up every time you train hard.</li>
<li>You want to start training but you are nervous about your back, knees or shoulders.</li>
<li>You keep picking up the same niggle in your sport.</li>
<li>You sit all day and have the aches that come with it.</li>
</ul>"""),
            ("Where we stop and your physio starts", """
<p>This is the most important thing on this page. If you are in pain, have a recent injury, or something is getting worse, see a doctor or physiotherapist first. They diagnose. They treat. A coach does not.</p>
<p>Once you have that diagnosis and clearance to train, Don takes over the strength side. If your physio has given you exercises or restrictions, bring them to your first session and your programme is built around them. He is happy to follow their guidance, and to stay out of their lane.</p>"""),
            ("What a session covers", """
<ul>
<li><strong>Movement assessment:</strong> how you squat, hinge, push, pull and balance, and where it breaks down.</li>
<li><strong>Loading what is weak:</strong> most recurring injuries are a strength problem somewhere nearby.</li>
<li><strong>Mobility where you are stiff:</strong> often the joint above or below the one that hurts.</li>
<li><strong>Single leg and single arm work</strong> to even out the side you have been favouring.</li>
<li><strong>Core and trunk control</strong> so your spine is braced under load.</li>
<li><strong>Technique</strong> on everything, because bad positions under load are how most gym injuries happen.</li>
</ul>"""),
            ("Common problem areas", """
<table>
<thead><tr><th>Area</th><th>What usually sits behind it</th><th>What we build</th></tr></thead>
<tbody>
<tr><td>Lower back</td><td>Weak glutes and trunk, stiff hips, poor hinge technique</td><td>Hip hinge pattern, glute strength, carries, trunk control</td></tr>
<tr><td>Knees</td><td>Weak quads and glutes, poor single leg control, stiff ankles</td><td>Split squats, step-ups, controlled lowering, ankle mobility</td></tr>
<tr><td>Shoulders</td><td>Stiff upper back, weak upper back muscles, overhead pressing with no prep</td><td>Rows, scapular control, thoracic mobility, graded pressing</td></tr>
<tr><td>Hamstrings</td><td>Sprinting or kicking without the strength to back it up</td><td>Romanian deadlifts, Nordic curls, gradual speed exposure</td></tr>
<tr><td>Ankles</td><td>Old sprains that never got rehabbed properly</td><td>Balance work, calf strength, hopping progressions</td></tr>
</tbody>
</table>"""),
            ("Returning to training in stages", """
<p>The fastest way back is rarely the quickest. Pushing straight to your old weights is how people re-injure the same thing twice. Programmes move through clear stages, and you only move up when the current stage is comfortable.</p>
<ol>
<li><strong>Tolerate:</strong> easy range, light load, nothing that provokes symptoms.</li>
<li><strong>Load:</strong> build strength through the full range you can control.</li>
<li><strong>Challenge:</strong> heavier work, single leg or single arm, trunk under load.</li>
<li><strong>Speed and impact:</strong> jumping, sprinting and striking, added last.</li>
<li><strong>Return:</strong> back to full training, with the prevention work kept in.</li>
</ol>"""),
            ("Prevention: keeping it from coming back", """
<p>Once you are back, the work that got you there becomes the work that keeps you there. Most clients keep two or three of their rehab exercises in the warm-up permanently. It costs ten minutes a week and it is the difference between one bad episode and a recurring problem.</p>
<p>This pairs naturally with <a href="{root}services/mobility-flexibility.html">mobility and flexibility training</a> and with <a href="{root}services/strength-conditioning.html">sport performance and strength work</a> once you are cleared for full loading.</p>"""),
            ("Training around a problem, not through it", """
<ul class="ticks">
<li>Tell your coach about every injury, operation and medication at the assessment.</li>
<li>Sharp pain means stop. Discomfort and effort are different things.</li>
<li>A session can always be changed. A sore shoulder does not cancel leg day.</li>
<li>Sleep and food do more for recovery than any exercise.</li>
<li>Progress is measured in what you can do again, not just in kilos.</li>
</ul>"""),
        ],
        "faqs": [
            ("Can you treat my injury?", "No. Coach Don is a fitness and performance coach, not a physiotherapist or a doctor. See a medical professional for diagnosis and treatment first, then he builds your strength back around their advice."),
            ("Do I need clearance from a doctor before starting?", "For a recent injury, an operation or anything getting worse, yes. For an old niggle that has settled, tell your coach about it at the assessment and the programme is built around it."),
            ("Will you work with my physiotherapist?", "Yes. Bring their exercises and restrictions to your first session and your training is planned to fit alongside them."),
            ("I have a bad back. Is training safe for me?", "For most people, well coached strength training is one of the better things they can do for a history of back pain. It is planned carefully, starts light and progresses only when you are comfortable."),
            ("How long before I can train normally again?", "It depends on the injury and how long it has been there. Programmes move in stages and you progress when the current stage feels easy, not on a fixed calendar."),
        ],
    },
]

# Icons for each service card (inline SVG paths, 24x24 viewBox)
ICONS = {
    "personal-training": "M12 2a3 3 0 1 1 0 6 3 3 0 0 1 0-6Zm-6 20v-6l-2-1 2-6h12l2 6-2 1v6h-3v-6h-6v6Z",
    "fitness-training": "M2 10h2V8h2v8H4v-2H2v-4Zm4-3h3v10H6V7Zm4 4h4v2h-4v-2Zm5-4h3v10h-3V7Zm3 1h2v2h2v4h-2v2h-2V8Z",
    "mma-training": "M7 4h7a4 4 0 0 1 4 4v2a3 3 0 0 1-1 2.2V17a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3v-3H5a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2h1V5a1 1 0 0 1 1-1Zm1 3v4h7V8a1 1 0 0 0-1-1H8Z",
    "jeet-kune-do-martial-arts": "M14 3a2 2 0 1 1 0 4 2 2 0 0 1 0-4Zm-3.5 5h4l3 3 3.5-1 .5 2-4.5 1.5-2-2-1 3 3 3v4.5h-2v-3.7l-3-2.8-1.5 3.5H4v-2h5.2L11 9.6l-1.8.8L7.5 13l-1.7-1 2-3.3Z",
    "boxing-kickboxing-fitness": "M8 3h6a5 5 0 0 1 5 5v3a4 4 0 0 1-2 3.5V19a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2v-3H6a3 3 0 0 1-3-3v-2a3 3 0 0 1 3-3h1V4a1 1 0 0 1 1-1Zm1 2v6h2V5H9Z",
    "calisthenics-training": "M3 4h18v2h-2v2h-2V6H7v2H5V6H3V4Zm9 4a2 2 0 1 1 0 4 2 2 0 0 1 0-4Zm-3 5h6l1 4-2 1-.5-2h-3l-.5 2-2-1 1-4Zm0 6h6v2H9v-2Z",
    "strength-conditioning": "M1 11h3V8h3v8H4v-3H1v-2Zm7-5h3v12H8V6Zm5 5h-1v2h1v-2Zm1-5h3v12h-3V6Zm4 2h3v3h2v2h-2v3h-3V8Z",
    "weight-loss-training": "M12 2s6 5 6 11a6 6 0 0 1-12 0c0-3 2-5 2-5s0 3 2 4c0-5 2-10 2-10Zm0 12c-1 1-2 2-2 3.5a2 2 0 0 0 4 0c0-1.5-1-2.5-2-3.5Z",
    "group-fitness": "M8 4a3 3 0 1 1 0 6 3 3 0 0 1 0-6Zm8 1a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM2 20v-3a5 5 0 0 1 10 0v3H2Zm12 0v-3c0-1.3-.4-2.5-1-3.5a4 4 0 0 1 9 2.5v4h-8Z",
    "mobility-flexibility": "M12 2a2 2 0 1 1 0 4 2 2 0 0 1 0-4ZM4 8h16v2h-6v4l3 7h-2.2L12 15l-2.8 6H7l3-7v-4H4V8Z",
    "online-training": "M4 5h16a1 1 0 0 1 1 1v9H3V6a1 1 0 0 1 1-1Zm1 2v6h14V7H5ZM2 16h20v2a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1v-2Zm8-7.5 4 2.5-4 2.5v-5Z",
    "injury-prevention-rehab": "M12 2 4 5v6c0 5 3.4 9.4 8 11 4.6-1.6 8-6 8-11V5l-8-3Zm1 6v3h3v2h-3v3h-2v-3H8v-2h3V8h2Z",
    "aerobics-cardio": "M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11Zm-5-10h2.5l1.5-2.5 2 5 1.5-2.5H17v-1.5h-3.2l-.8 1.4-2-5-2.3 3.6H7V11Z",
    "kids-teens-fitness": "M9 3a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5Zm7 3a2 2 0 1 1 0 4 2 2 0 0 1 0-4ZM5 21v-6l-1-1 2-5h6l2 5-1 1v6h-2.5v-5h-3v5H5Zm10 0v-4l-1-1 1.2-4h3.6L20 16l-1 1v4h-4Z",
}
