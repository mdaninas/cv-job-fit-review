import os

MAX_UPLOAD_SIZE_BYTES = 5 * 1024 * 1024
MASKED_PREVIEW_LIMIT = 3500

# CORS origins. Localhost is always allowed for local dev. Production origins
# (e.g. your Vercel URL) are supplied via the ALLOWED_ORIGINS env var on the host,
# comma-separated and WITHOUT a trailing slash. Example:
#   ALLOWED_ORIGINS=https://careerfit.vercel.app,https://www.mydomain.com
ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

_extra_origins = os.environ.get("ALLOWED_ORIGINS", "")
ALLOWED_ORIGINS += [origin.strip() for origin in _extra_origins.split(",") if origin.strip()]

SKILL_CATALOG = {
    "Python": {
        "aliases": ["python", "py"],
        "category": "Programming",
        "learning": [
            "Refresh Python fundamentals, data structures, and file processing.",
            "Build a small CLI or API project that reads and transforms real data.",
            "Document the project with inputs, outputs, and tradeoffs.",
        ],
    },
    "JavaScript": {
        "aliases": ["javascript", "js", "ecmascript"],
        "category": "Programming",
        "learning": [
            "Review modern JavaScript syntax, async functions, modules, and fetch.",
            "Build an interactive browser feature with clean state handling.",
            "Add error states and document the user flow.",
        ],
    },
    "TypeScript": {
        "aliases": ["typescript", "ts"],
        "category": "Programming",
        "learning": [
            "Practice typing functions, API responses, and component props.",
            "Convert a small JavaScript module into TypeScript.",
            "Add strict checks and fix the type errors intentionally.",
        ],
    },
    "React": {
        "aliases": ["react", "react.js", "reactjs"],
        "category": "Frontend",
        "learning": [
            "Review component composition, props, local state, and effects.",
            "Build a form-driven app with loading, success, and error states.",
            "Split repeated UI into reusable components.",
        ],
    },
    "Vite": {
        "aliases": ["vite"],
        "category": "Frontend",
        "learning": [
            "Create a Vite app and understand the dev/build workflow.",
            "Practice using environment variables for API endpoints.",
            "Deploy a static build to a free hosting target.",
        ],
    },
    "HTML": {
        "aliases": ["html", "html5"],
        "category": "Frontend",
        "learning": [
            "Review semantic HTML landmarks, forms, and accessibility labels.",
            "Build a page with clear heading hierarchy and form validation.",
            "Test keyboard navigation from start to finish.",
        ],
    },
    "CSS": {
        "aliases": ["css", "css3"],
        "category": "Frontend",
        "learning": [
            "Practice responsive layout with grid, flexbox, and media queries.",
            "Create a token-based color and spacing system.",
            "Polish one existing screen for mobile and desktop.",
        ],
    },
    "Tailwind CSS": {
        "aliases": ["tailwind", "tailwind css", "tailwindcss"],
        "category": "Frontend",
        "learning": [
            "Learn utility-first layout, spacing, color, and responsive variants.",
            "Rebuild one component with reusable class patterns.",
            "Keep shared tokens in configuration where useful.",
        ],
    },
    "FastAPI": {
        "aliases": ["fastapi", "fast api"],
        "category": "Backend",
        "learning": [
            "Review path operations, request validation, and response models.",
            "Build one upload endpoint and one JSON endpoint.",
            "Add CORS, error handling, and API docs checks.",
        ],
    },
    "Django": {
        "aliases": ["django"],
        "category": "Backend",
        "learning": [
            "Review models, views, routing, and admin basics.",
            "Build a small CRUD app with validation.",
            "Write a short README explaining the architecture.",
        ],
    },
    "Flask": {
        "aliases": ["flask"],
        "category": "Backend",
        "learning": [
            "Review routing, request parsing, and templates or JSON responses.",
            "Build a small API with clear error responses.",
            "Add tests for one successful and one failed request.",
        ],
    },
    "Node.js": {
        "aliases": ["node", "node.js", "nodejs"],
        "category": "Backend",
        "learning": [
            "Review Node runtime basics, npm scripts, and server patterns.",
            "Build a small Express or native HTTP endpoint.",
            "Practice handling async errors safely.",
        ],
    },
    "Express": {
        "aliases": ["express", "express.js", "expressjs"],
        "category": "Backend",
        "learning": [
            "Review middleware, routing, request validation, and error handlers.",
            "Build a JSON API with input validation.",
            "Add a small integration test suite.",
        ],
    },
    "REST API": {
        "aliases": ["rest", "rest api", "restful", "restful api"],
        "category": "Backend",
        "learning": [
            "Review HTTP methods, status codes, and resource naming.",
            "Design a small API contract before implementing it.",
            "Document requests and responses with examples.",
        ],
    },
    "GraphQL": {
        "aliases": ["graphql", "graph ql"],
        "category": "Backend",
        "learning": [
            "Review schema design, queries, mutations, and resolvers.",
            "Build one small read query and one mutation.",
            "Compare tradeoffs against a REST endpoint.",
        ],
    },
    "PostgreSQL": {
        "aliases": ["postgresql", "postgres", "psql"],
        "category": "Database",
        "learning": [
            "Review table design, joins, indexes, and constraints.",
            "Write queries for filtering, aggregation, and relationships.",
            "Explain one query plan and optimize it.",
        ],
    },
    "MySQL": {
        "aliases": ["mysql"],
        "category": "Database",
        "learning": [
            "Review relational schema design and SQL query basics.",
            "Practice joins, grouping, and indexes.",
            "Create a short schema for a portfolio project.",
        ],
    },
    "MongoDB": {
        "aliases": ["mongodb", "mongo"],
        "category": "Database",
        "learning": [
            "Review document modeling and common query patterns.",
            "Build a small collection with validation rules.",
            "Compare document modeling against relational modeling.",
        ],
    },
    "SQL": {
        "aliases": ["sql"],
        "category": "Database",
        "learning": [
            "Practice selects, joins, grouping, and subqueries.",
            "Solve 10 query exercises on realistic datasets.",
            "Add before-and-after query examples to your notes.",
        ],
    },
    "Pandas": {
        "aliases": ["pandas"],
        "category": "Data",
        "learning": [
            "Review dataframe selection, cleaning, grouping, and merging.",
            "Analyze one CSV dataset and summarize insights.",
            "Export clean results and chart one useful finding.",
        ],
    },
    "NumPy": {
        "aliases": ["numpy", "np"],
        "category": "Data",
        "learning": [
            "Review arrays, indexing, broadcasting, and vectorized operations.",
            "Rewrite one loop-heavy calculation with NumPy.",
            "Explain when vectorization improves performance.",
        ],
    },
    "scikit-learn": {
        "aliases": ["scikit-learn", "sklearn", "scikit learn"],
        "category": "Machine Learning",
        "learning": [
            "Review preprocessing, model fitting, and evaluation metrics.",
            "Train a small classifier or similarity model locally.",
            "Explain model limits and validation choices in a README.",
        ],
    },
    "Machine Learning": {
        "aliases": ["machine learning", "ml"],
        "category": "Machine Learning",
        "learning": [
            "Review supervised learning, validation, metrics, and overfitting.",
            "Build a baseline model before trying advanced methods.",
            "Write a short model card with limitations.",
        ],
    },
    "Deep Learning": {
        "aliases": ["deep learning", "dl", "neural network", "neural networks"],
        "category": "Machine Learning",
        "learning": [
            "Review neural network basics, activation functions, and training loops.",
            "Run a small CPU-friendly tutorial model.",
            "Compare results against a simpler baseline.",
        ],
    },
    "NLP": {
        "aliases": ["nlp", "natural language processing"],
        "category": "Machine Learning",
        "learning": [
            "Review tokenization, bag-of-words, TF-IDF, and embeddings.",
            "Build a text classifier or similarity checker with scikit-learn.",
            "Explain preprocessing choices and failure cases.",
        ],
    },
    "TF-IDF": {
        "aliases": ["tf-idf", "tfidf", "tf idf"],
        "category": "Machine Learning",
        "learning": [
            "Review term frequency, inverse document frequency, and sparse vectors.",
            "Implement a two-document similarity demo.",
            "Compare results with and without stop words.",
        ],
    },
    "PyTorch": {
        "aliases": ["pytorch", "torch"],
        "category": "Machine Learning",
        "learning": [
            "Review tensors, datasets, modules, and training loops.",
            "Run a small CPU tutorial and log metrics.",
            "Document where PyTorch is useful compared with scikit-learn.",
        ],
    },
    "TensorFlow": {
        "aliases": ["tensorflow", "tf", "keras"],
        "category": "Machine Learning",
        "learning": [
            "Review tensors, model layers, and the fit/evaluate workflow.",
            "Train a small CPU-friendly model.",
            "Compare training behavior with a simpler baseline.",
        ],
    },
    "Git": {
        "aliases": ["git"],
        "category": "Tools",
        "learning": [
            "Practice branching, commits, diffs, and conflict resolution.",
            "Use clear commit messages on a small project.",
            "Add a changelog entry for a completed feature.",
        ],
    },
    "GitHub": {
        "aliases": ["github", "git hub"],
        "category": "Tools",
        "learning": [
            "Practice pull requests, issues, and repository READMEs.",
            "Create a portfolio repo with setup and demo instructions.",
            "Use issues to track improvements.",
        ],
    },
    "Docker": {
        "aliases": ["docker", "container", "containers"],
        "category": "DevOps",
        "learning": [
            "Review images, containers, Dockerfiles, and compose files.",
            "Containerize one backend service locally.",
            "Document build and run commands clearly.",
        ],
    },
    "CI/CD": {
        "aliases": ["ci/cd", "cicd", "continuous integration", "continuous deployment"],
        "category": "DevOps",
        "learning": [
            "Review build, test, and deploy pipeline stages.",
            "Create a simple workflow that runs tests on every push.",
            "Add status notes to the project README.",
        ],
    },
    "AWS": {
        "aliases": ["aws", "amazon web services"],
        "category": "Cloud",
        "learning": [
            "Review core services such as IAM, S3, Lambda, and EC2.",
            "Deploy a small static or API project on a free-tier-friendly path.",
            "Document cost controls and security assumptions.",
        ],
    },
    "GCP": {
        "aliases": ["gcp", "google cloud", "google cloud platform"],
        "category": "Cloud",
        "learning": [
            "Review IAM, Cloud Run, Cloud Storage, and logging basics.",
            "Deploy one container or serverless app.",
            "Document setup and cleanup steps.",
        ],
    },
    "Azure": {
        "aliases": ["azure", "microsoft azure"],
        "category": "Cloud",
        "learning": [
            "Review resource groups, app hosting, storage, and identity basics.",
            "Deploy a small app and monitor its logs.",
            "Document cleanup steps to avoid cost surprises.",
        ],
    },
    "Linux": {
        "aliases": ["linux", "unix", "bash", "shell"],
        "category": "Tools",
        "learning": [
            "Practice file navigation, pipes, permissions, and process checks.",
            "Write small scripts for repeatable project setup tasks.",
            "Keep commands documented in README setup sections.",
        ],
    },
    "Excel": {
        "aliases": ["excel", "spreadsheet", "spreadsheets"],
        "category": "Data",
        "learning": [
            "Practice formulas, pivot tables, filtering, and basic charts.",
            "Analyze one dataset and summarize the result.",
            "Export a clean table for stakeholders.",
        ],
    },
    "Power BI": {
        "aliases": ["power bi", "powerbi"],
        "category": "Data",
        "learning": [
            "Review data import, relationships, measures, and dashboards.",
            "Build one dashboard from a CSV dataset.",
            "Write a short insight summary for the dashboard.",
        ],
    },
    "Tableau": {
        "aliases": ["tableau"],
        "category": "Data",
        "learning": [
            "Review dimensions, measures, filters, and dashboard layout.",
            "Build one interactive dashboard from a public dataset.",
            "Summarize what decisions the dashboard supports.",
        ],
    },
    "Data Analysis": {
        "aliases": ["data analysis", "data analyst", "analytics"],
        "category": "Data",
        "learning": [
            "Review framing questions, cleaning data, and communicating findings.",
            "Analyze a dataset and create three actionable observations.",
            "Package the analysis in a short portfolio case study.",
        ],
    },
    "Data Visualization": {
        "aliases": ["data visualization", "dataviz", "data viz", "visualization"],
        "category": "Data",
        "learning": [
            "Review chart selection, labels, color, and annotation basics.",
            "Create two charts that answer different questions.",
            "Ask a peer to interpret the chart without extra explanation.",
        ],
    },
    "Communication": {
        "aliases": ["communication", "komunikasi", "presentasi", "presentation"],
        "category": "Soft Skill",
        "learning": [
            "Practice writing concise project summaries with context and impact.",
            "Prepare a five-minute explanation of one portfolio project.",
            "Ask for feedback on clarity, structure, and examples.",
        ],
    },
    "Problem Solving": {
        "aliases": ["problem solving", "pemecahan masalah", "analytical thinking"],
        "category": "Soft Skill",
        "learning": [
            "Practice breaking vague problems into inputs, constraints, and outputs.",
            "Write solution tradeoffs before implementing a feature.",
            "Add before-and-after evidence to your portfolio notes.",
        ],
    },
    "Leadership": {
        "aliases": ["leadership", "team lead", "mentoring", "mentor"],
        "category": "Soft Skill",
        "learning": [
            "Document examples where you guided planning, review, or delivery.",
            "Practice giving structured feedback on a teammate's work.",
            "Prepare one STAR story about ownership and team impact.",
        ],
    },
    "Java": {
        "aliases": ["java"],
        "category": "Programming",
        "learning": [
            "Review OOP fundamentals, collections, and exception handling.",
            "Build a small console or REST service with clean structure.",
            "Add unit tests for the core logic.",
        ],
    },
    "C++": {
        "aliases": ["c++", "cpp"],
        "category": "Programming",
        "learning": [
            "Review memory management, references, and the standard library.",
            "Implement a small data-structure or algorithm project.",
            "Profile and document one performance improvement.",
        ],
    },
    "C#": {
        "aliases": ["c#", "csharp", "c sharp", ".net", "dotnet"],
        "category": "Programming",
        "learning": [
            "Review C# types, LINQ, and async patterns.",
            "Build a small .NET API or console app.",
            "Add tests and clear error handling.",
        ],
    },
    "Go": {
        "aliases": ["golang", "go lang"],
        "category": "Programming",
        "learning": [
            "Review goroutines, channels, structs, and interfaces.",
            "Build a small HTTP service with the standard library.",
            "Add table-driven tests for the handlers.",
        ],
    },
    "Ruby": {
        "aliases": ["ruby", "ruby on rails", "rails"],
        "category": "Programming",
        "learning": [
            "Review Ruby syntax, blocks, and common idioms.",
            "Build a small CRUD app or script.",
            "Add tests with RSpec or Minitest.",
        ],
    },
    "PHP": {
        "aliases": ["php", "laravel"],
        "category": "Programming",
        "learning": [
            "Review modern PHP syntax, composer, and request handling.",
            "Build a small API or page with input validation.",
            "Add a couple of tests and document setup.",
        ],
    },
    "Kotlin": {
        "aliases": ["kotlin"],
        "category": "Programming",
        "learning": [
            "Review null safety, data classes, and coroutines.",
            "Build a small Android screen or backend endpoint.",
            "Add tests for the main logic.",
        ],
    },
    "Swift": {
        "aliases": ["swift", "swiftui"],
        "category": "Programming",
        "learning": [
            "Review optionals, structs, protocols, and SwiftUI views.",
            "Build a small single-screen app.",
            "Document the state and data flow.",
        ],
    },
    "Kubernetes": {
        "aliases": ["kubernetes", "k8s"],
        "category": "DevOps",
        "learning": [
            "Review pods, deployments, services, and config maps.",
            "Deploy one containerized app to a local cluster (kind/minikube).",
            "Document the manifests and rollout steps.",
        ],
    },
    "Redis": {
        "aliases": ["redis"],
        "category": "Database",
        "learning": [
            "Review key-value patterns, expiry, and common data types.",
            "Add caching to one endpoint and measure the difference.",
            "Document cache invalidation choices.",
        ],
    },
    "Apache Spark": {
        "aliases": ["spark", "apache spark", "pyspark"],
        "category": "Data",
        "learning": [
            "Review RDDs, DataFrames, and lazy evaluation.",
            "Process one larger-than-memory dataset locally.",
            "Explain one transformation vs action distinction in notes.",
        ],
    },
    "Apache Airflow": {
        "aliases": ["airflow", "apache airflow"],
        "category": "Data",
        "learning": [
            "Review DAGs, operators, scheduling, and dependencies.",
            "Build a small two-task pipeline that runs on a schedule.",
            "Document retries and failure handling.",
        ],
    },
    "Kafka": {
        "aliases": ["kafka", "apache kafka"],
        "category": "Data",
        "learning": [
            "Review topics, partitions, producers, and consumers.",
            "Build a small produce/consume demo locally.",
            "Explain delivery guarantees in a short note.",
        ],
    },
    "Jupyter": {
        "aliases": ["jupyter", "jupyter notebook"],
        "category": "Data",
        "learning": [
            "Practice clean, well-documented notebook structure.",
            "Turn one analysis into a readable, reproducible notebook.",
            "Export results and a short summary for stakeholders.",
        ],
    },
    "Matplotlib": {
        "aliases": ["matplotlib"],
        "category": "Data",
        "learning": [
            "Review figures, axes, labels, and styling.",
            "Recreate two charts with clear annotations.",
            "Build a small reusable plotting helper.",
        ],
    },
    "Seaborn": {
        "aliases": ["seaborn"],
        "category": "Data",
        "learning": [
            "Review statistical plot types and themes.",
            "Visualize distributions and relationships in one dataset.",
            "Pair each chart with a one-line insight.",
        ],
    },
    "Statistics": {
        "aliases": ["statistics", "statistical analysis", "statistik", "hypothesis testing"],
        "category": "Data",
        "learning": [
            "Review descriptive stats, distributions, and significance.",
            "Run one hypothesis test end to end on real data.",
            "Write up assumptions and caveats clearly.",
        ],
    },
    "A/B Testing": {
        "aliases": ["a/b testing", "ab testing", "a b testing", "split testing"],
        "category": "Data",
        "learning": [
            "Review experiment design, sample size, and metrics.",
            "Analyze one experiment dataset and state the result.",
            "Document pitfalls like peeking and multiple comparisons.",
        ],
    },
    "Agile": {
        "aliases": ["agile", "scrum", "kanban"],
        "category": "Methodology",
        "learning": [
            "Review iterations, backlogs, and review/retro ceremonies.",
            "Run one small project with a visible board and short cycles.",
            "Reflect on one improvement after a sprint or cycle.",
        ],
    },
    "Jira": {
        "aliases": ["jira"],
        "category": "Tools",
        "learning": [
            "Practice issues, boards, sprints, and basic workflows.",
            "Track a small project from backlog to done.",
            "Use clear, consistent ticket descriptions.",
        ],
    },
}

