# Agent Labs

A carefully curated collection of labs, notes, and graded assignments from multiple DeepLearning.ai courses focused on prompt engineering, LLM systems, agentic workflows, LangChain/LangGraph, multi-agent frameworks, RAG, and advanced system designs.  
This repository serves as a practical foundation for for understanding all the basics before starting building real agentic applications, from simple prompt pipelines to multi-agent orchestration and production-ready AI systems.

---

## Contents

- **00_agentic_ai_course:** Foundations of agentic AI, covering core design patterns such as reflection, tool use, planning for multi-agent workflows, and evaluation methods.  
- **01_prompt_engineering:** Prompting techniques, best-practice patterns, and structured output strategies.  
- **02_building_systems_with_ChatGPT_API:** System design with OpenAI APIs, tool use, function calling, and evaluation.  
- **03_langchain:** Chains, tool integrations, workflow modularity, and system patterns.  
- **04_langGraph:** Graph-based agentic workflow design with nodes, edges, and stateful reasoning.  
- **05_crewAI:** Multi-agent collaboration using CrewAI (roles, tasks, tools, and handoffs).  
- **06_autoGen:** Multi-agent collaboration using AutoGen. 
- **07_rag_course:** Retrieval-Augmented Generation concepts such as embeddings, retrieval functions, chunking, vector databases, and evaluation.
- **08_dspy:** Programmatic LLM pipelines using DSPy's signatures, modules, ReAct agents, and automatic prompt optimization.

---

## Purpose

This repo is my playground and knowledge base for building modern agentic AI applications. Every module contributes toward developing scalable agents for real-world use cases.

---

## Knowledge Map

### Agentic AI Course
#### Core Concepts
- **Agent:** LLM + Tools + Memory + (optional) Planner
- **Agentic AI:** orchestrated workflows of one or multiple agents that plan, reflect, and act autonomously toward high-level goals
- **Degrees of autonomy:** low when we hard-code the steps, high when the LLM decides the steps and the tools
- **Execution modes:** sequential, parallelel
- **Task decomposition:** break complex tasks into smaller steps using reusable building blocks:
  - Models: LLMs and other AI models
  - Tools: APIs, web search, RAG, databases, code execution, etc
- **Tool types:** 
  - GET requests: retrieve information, e.g. weather, prices, external content
  - POST requests: send or create data, e.g. send emails, store files, publish content
- **Memory:**
  - Short-term memory: information needed during the current task
  - Long-term memory: information retained across tasks or sessions
- **Guardrails:** mechanisms that constrain agent behavior, enforce rules, and prevent unsafe or invalid actions
- **Feedback loops:** use self-critique, external feedback, tool results, or new knowledge to improve an output
- - **Model selection:** 
  - Different steps can use different models
  - Use stronger models for difficult reasoning and smaller models for simpler tasks when appropriate
  - Libraries such as `aisuite` can make it easier to experiment with different LLM providers/models

#### Design Patterns
- **Reflection**
  - Generate an initial output
  - Ask the same or another LLM to critique it
  - Improve the output using the feedback
  - Reflection can also use external feedback such as web search results, tools, known bugs, or documented errors
  - Reflection prompts should explicitly state: what to check, which criteria to use, and clearly indicate reflection action
  - A reasoning model can be useful for the reflection step
- **Tool use**
  - Give the LLM access to external capabilities through structured tool definitions
  - Prefer structured inputs/outputs such as JSON schemas
  - Tools can provide information or perform actions
- **Planning**
  - Let an LLM determine the sequence of actions required to accomplish a task (inspired by HuggingGPT paper)
  - Represent plans as structured data, preferably JSON rather than free-form Markdown
  - Planning can be implemented with:
    - A dedicated planner LLM
    - Code-based workflows
    - A combination of both
  - Code-based planning provides more deterministic control when the workflow is known
- **Multi-agent collaboration**
  - Divide a complex task among specialized agents
  - Common communication patterns:
    - Linear: `Agent A → Agent B → Agent C`
    - Hierarchical: manager → specialized agents
    - Deep hierarchical: multiple levels of managers and workers
    - All-to-all: all agents communicate with multiple each other agents
  - A planner can dynamically determine which agents should run and in what order

#### Evaluation
- **Why evaluate:** agentic systems contain multiple components and failure points, so evaluating only the final answer is often insufficient. 2 types: objective and subjective
- **Objective evaluation:** use code 
  - Exact match: `prediction == ground_truth` when a ground-truth answer exists
  - Threshold-based metrics: `prediction >= threshold` or `prediction <= threshold` when a ground-truth answer does not exist
- **Subjective evaluation:** use an LLM (same or different) as a judge when correctness is difficult to measure directly
  - Rubric-based evaluation with `0/1` criteria
  - Ideal-answer comparison
- **Evaluation by ground truth:**
  - Ground truth available → compare against expected results
  - No ground truth → use rubrics, LLM judges, or human evaluation
- **Evaluation scope:**
  - End-to-end evaluation: evaluate the complete agentic workflow
  - Component-level evaluation: evaluate individual agents, tools, prompts, or workflow steps
- **Trace analysis:**
  - examine inputs/outputs, traces, and spans to identify how the system behaves and where failures occur
- **Error analysis:**
  - Collect failed examples
  - Identify where and why the failure occurred
  - Categorize recurring errors
- **Improving performance:**
  - Improve prompts
  - Try (change or combine) different models
  - Improve task decomposition
  - Add better tools or external knowledge
  - Modify the workflow or agent architecture 
  - Fine-tune when appropriate

#### Development Process Summary 
1. **Build** a simple end-to-end agentic workflow (quick and dirty implementation)
2. **Run** the workflow on a small initial evaluation set, e.g. 10 examples
3. **Examine outputs and traces** to understand how the system behaves
4. **Build evaluations** for both the complete workflow and its components
5. **Compute metrics** such as correctness, latency, cost, task-specific quality, etc
6. **Perform error analysis** on failed cases
7. **Identify the responsible component** or failure mode
8. **Improve** prompts, models, tools, decomposition, or workflow design
9. **Re-run the evaluations**
10. **Add edge cases** to the evaluation set
11. **Repeat the build → run → evaluate → fix loop**

> Start with a small evaluation set, learn from failures, and continuously expand the eval set with new edge cases.

#### Examples
- **Essay writer**
  - User topic → research with/without web search tool → first draft → human review → revision
  - Can be extended into a research workflow with parallel search agents
- **Research agent**
  - Web search + arXiv search → synthesize findings → writer → editor → final Markdown report
  - Specialized research agents can be designed for a specific domain or topic
- **Invoice processing**
  - PDF → extract/understand information with an LLM → update database
- **Customer email agent**
  - Extract key information → find relevant customer records → draft response → request human review
- **Customer service agent**
  - User query → planner agent → specialized steps such as: retrieve item description, check inventory, retrieve price, generate response
  - The planner decides the sequence of actions and the tools usage, using 3-4 agents
- **Chart generation with reflection**
  - CSV → LLM generates Python → execute code → chart → LLM critiques chart → modify code → execute again
  - The generator and critic can use the same or different models
- Sales visualization with code critic
- **Dataset / SQL agent**
  - User question → generate SQL → reflect/critique SQL → execute query → generate final answer
- **Email/calendar assistant**
  - Understand request → inspect calendar → find available times → create/delete appointment → generate response
  - Can use a planner or a fixed sequence of specialized LLM calls
- **Instagram marketing assistant**
  - Image + user request → LLM → marketing copy/content asset
- **Database question answering**
  - User query → planning → code/SQL execution → retrieve results → generate answer
- **Agentic marketing team**
  - Specialized agents: Researcher, Graphic designer, Writer
  - Linear workflow: `Researcher → Designer → Writer`
  - Planner-based workflow: Marketing manager/planner dynamically decides which agents to use and in what order

#### Key Takeaways
- Agentic AI is primarily about **orchestrating models, tools, memory, and workflows**, not simply using a more capable LLM
- Start with the **simplest workflow** that solves the task
- Use **parallelization** when tasks are independent and latency matters
- Use **planning** when the sequence of actions cannot be easily hard-coded
- Use **reflection** when errors can be detected and corrected
- Use **multiple specialized agents** when decomposition genuinely improves the system
- Prefer **structured interfaces**, especially JSON schemas, between components
- Build evaluations early and improve the system through an iterative **build → run → evaluate → fix** loop
- Track **accuracy, latency, cost, and task-specific quality**
- Keep a personal evaluation set and continuously add difficult edge cases

#### Course Repository
- [agentic-ai-public](https://github.com/https-deeplearning-ai/agentic-ai-public)
  
---

### Prompt Engineering for LLMs
#### Core Principles
- **Clear & specific instructions**: delimiters, define clear tasks, capture edge cases, structured output, condition checks, few-shot prompting
- **Give the model time to think**: specify steps, ask for step-by-step reasoning, private reasoning before answer (ask to work on its own solution before rushing to a conclusion), allow hidden internal steps that guide thinking without showing them in the final answer (“Think through the solution step by step internally, but only give me the final answer.”
)

#### Common Task Patterns
- Marketing text generation (length, format, focus), e.g., product descriptions
- Review summarization  
- Sentiment/emotion analysis  
- Information extraction, e.g., topics from text
- Alert creation, e.g., flag negative reviews or if a topic is mentioned
- Transformations: translation, tone, format conversion, grammar checks  
- Customer-service workflows, e.g., send apology email if negative sentiment detected
- Multi-turn chatbots with memory (e.g., pizza order bot)

---

### Building With ChatGPT API
#### LLM Types
- **Base LLM**: Predicts next word 
- **Instruction-tuned LLM**: Follows instructions
- Roles: system (sets the tone/behavior), user (prompts), assistant (responses) 
- Token limits = input context + output completion

#### Development Speed
- Prompt-based: hours
- Supervised Learning: 6+ months (data + training + deployment)

#### Prompt Chaining
- Break down tasks  
- Manage context and reduce cost  
- Human-in-loop  
- State tracking  
- Tool integration  

#### LLM Cost Optimization
- Shorter prompts
- Lower-cost models for simple tasks
- Reduce output length
- Use embeddings + retrieval for knowledge-intensive tasks

#### How to Choose an LLM
- Capabilities (reasoning, coding, knowledge, creativity)
- Context length
- Cost
- Latency
- Training data cutoff date

#### Techniques to Improve LLM Outputs
- Temperature and top-p tuning  
- Output constraints (formatting, length)
- Few-shot prompting
- Chain-of-thought prompting (add "Think step-by-step" to prompt)
- Encourage self-reflection (e.g., "Before answering, check your work.")
- Encourage reasoning (e.g., "Explain your reasoning by breaking down the problem: step1:..., step2....")
- Citations for hallucination reduction

#### Examples
- Write a poem with specific style keywords and length
- Classify customer queries to handle different cases
- Use moderation to detect policy violations in user input and LLM's output
- Detect prompt injections  
- build simple knowledge base using JSON data, dict of dicts

#### Full Workflow Example with Moderation and Validation
1. Moderate user input  
2. Extract products  
3. Lookup data for product's info 
4. Generate answer  
5. Moderate output  
6. Validate correctness (check by LLM) 
7. Respond

---

### LangChain — LLM Application Development
#### Core Components
- Template prompts
- LLMs  
- Tools  
- Retrievers  
- Output parsers (convert LLM output into structured format; use ResponseSchema + StructuredOutputParser) 
- Memory  

All components are combined into **Chains** defining thought-action-observation loops.

#### Chains
- SimpleSequentialChain (single input/output)
- SequentialChain (multiple inputs/outputs)  
- RouterChain  
- LCEL (`prompt | llm | parser`)

#### Typical Use Cases
- Translation, tone change  
- Summaries, descriptions (of products, reviews, companies)
- Multilingual review → English → Summary → Follow-up response  
- Router-based problem solving (math, coding, general questions)
- Product Q&A with KB  
- artificial Q&A generation + evaluation  
- Simple agents with search/math/custom tools  

#### Full Workflow Example for Q&A Over Documents
1. Load documents (PDF, URL, YouTube, etc.)  
2. Split documents into chunks
3. Create embeddings for each chunk  
4. Store embeddings in a vector DB (e.g., Chroma) 
5. Retrieve relevant chunks using similarity search 
6. Optional: Compress / summarize chunks to reduce context size  
7. Pass retrieved chunks to LLM via Q&A chain (methods: stuff, map_reduce, refine, map_rerank)
8. Evaluate answer (optional: code check, LLM-as-judge, human feedback) 
9. Return final response to user

---

### LangChain Tools
#### Key Concepts
- Runnable protocol (to create chains that can be called like functions)
- Tool binding  
- Pydantic validation  
- Tagging vs extraction  

#### Tool Examples
- Weather  
- Web search + summarization  
- Joke generator  
- Entity extraction  
- Wikipedia  
- Routing with tools (e.g., wikipedia search tool, weather tool)
- Chatbots with memory  

---

### LangChain RAG
#### Pipeline
1. Load documents (PDF, URL, YouTube, etc.)  
2. Split into chunks  
3. Embed  
4. Store in vector DB (Chroma)  
5. Retrieve  
6. Compress (optional) as a trick to reduce doc size / improve relevance
7. Q&A chain: prompt → prompt template → retriever(chunks, embeddings, probably compression) LLM → answer

---

### LangGraph with Agents From Scratch
#### Core Concepts
- Graph-based control  
- Shared agent state (state vs memory) 
- Multi-agent orchestration  
- Human-in-loop nodes  
- Tavily search tool  

#### Examples
- Essay writer with reflection + criticism  
- Multi-step workflows with human-in-loop 

---

### CrewAI — Multi-Agent Framework
#### Key Elements
- Define **Agents → Tasks → Crew**  
- Tools on agent or task level  
- Memory  
- Async parallel execution  

#### Use Cases
- Essay research  
- Customer service support 
- Outreach campaigns (recognize high-value leads and create engaging messages to them) 
- Event planning (venue coordinator, logistics manager, and marketing&communication manager agents)
- Financial analysis agents (data analyst, trading strategy, risk management, and trade advisor agents)
- Job filtering + interview prep  

---

### Autogen — Multi-Agent Conversations
#### Concepts / Examples
- Writer vs critic reflection loops  
- Multi-agent discussion (e.g., stand-up comedy brainstorming) 
- Code writer + executor  
- Cost reporting (significant when in production) 
- Blog writing w/ SEO + ethics reviewers 
- Stock evaluation  

---

### RAG Course

#### Core Concepts
- **RAG (Retrieval-Augmented Generation):** LLM + your data. The LLM answers using your documents, not only what it learned in training
- **Components:**
  - **Knowledge base:** our documents and data. It can be:
    - Vector DB: text, search by meaning (the most common for RAG)
    - Relational DB: tables with exact values, e.g. prices, orders, dates
    - Other: files, APIs, the web
  - **Retriever:** finds the most relevant documents (search + metadata filtering)
  - **LLM:** writes the answer, based on these documents
- **Process:**
  - Indexing (before the questions): documents → chunks → embeddings → vector DB
  - Answering (every question): prompt → retriever → relevant docs → augmented prompt → LLM → answer + sources 
- **Why RAG:** LLMs do not know private, recent or very specific information. RAG gives it to them, with:
  - Fewer hallucinations: the answer is based on real documents
  - Easy updates: we change the documents, not the model
  - Sources: we can check every answer
  - **Why not put everything in the prompt?** It costs more, it is slower, and it may not fit in the context window (also, in long chats with many files, models can miss or forget details). RAG sends only the relevant text
- **Trade-offs:** quality vs speed vs cost. Every extra step can improve the answer, but adds time and money
- **Applications:**
  - Code assistants: the knowledge base is your repository
  - Company chatbots: manuals, policies, FAQs
  - Specialized knowledge: legal and medical documents
  - AI web search: the knowledge base is the internet
  - Personal assistants: emails, messages, calendar, contacts

#### Retriever
- **Goal:** return the relevant documents and leave out the irrelevant ones
- **Retriever = search + metadata filtering**
- **Search methods:**
  - **Keyword search:** finds the exact words of the prompt. Fast, good for names, codes and product numbers
    - TF-IDF: a word counts more when it is frequent in the document and rare in the others
    - BM25: improved TF-IDF, the standard today. Handles repeated words and long documents better
  - **Semantic search:** finds similar meaning, even with different words. Slower, but more flexible
    - An embedding model turns the text into vectors. Close vectors = similar meaning
    - Similarity: cosine, dot product, Euclidean distance
    - Use the same embedding model for the prompt and the documents
- **Metadata filtering:** strict yes/no rules, e.g. date, author, department, access rights. Not a search, it only narrows the results
- **Hybrid search:** all of them together, a strong default
  - **Architecture:** prompt → [keyword search + filter] and [semantic search + filter] → RRF → top-k docs
  - RRF (Reciprocal Rank Fusion): merges the two lists using the position of each doc, not its score
  - Weights: e.g. 70% semantic, 30% keyword. More keyword when exact words matter
  - Top-k: how many docs we return. Too few → we miss information, too many → noise and cost
- **Evaluation:** we need test prompts with the correct documents (ground truth)
  - **Search metrics:**
    - Precision: relevant retrieved / total retrieved. Low when we return irrelevant docs
    - Recall: relevant retrieved / total relevant. Low when we miss relevant docs. The most used
    - Example: 10 relevant docs exist, we return 12, and 8 are relevant → precision 8/12 = 67%, recall 8/10 = 80%
    - MAP@K: are the relevant docs high in the list?
    - MRR: how high is the first relevant doc, on average? (Reciprocal Rank = 1 / its position)
  - **Software metrics:** latency, throughput, memory, cost
  - Returning more docs usually raises recall but lowers precision
  - Measure after every change, to see if it really helps

#### Vector Databases and Better Retrieval
- **Vector database:** stores vectors and finds the closest ones fast, even among millions
  - Workflow: create a collection → load the chunks → create vectors and index → search
  - Examples: Weaviate, Chroma, Qdrant, Pinecone, PostgreSQL + pgvector
- **Vector search:**
  - KNN: compares the prompt with every vector. Exact, but slow with many documents
  - ANN: checks only some of the vectors. Much faster, but may miss the best match
  - HNSW: the most common ANN index. A graph with layers: big jumps at the top, small steps at the bottom
- **Techniques to improve retrieval:** start with good chunking, then add the others one by one
  - **Chunking (before indexing):** split the documents into smaller pieces
    - Why: one vector for a whole book is too general, and big texts fill the context window
    - Size: too big → many topics in one vector. Too small → the context is lost
    - Overlap: neighboring chunks share some text (e.g. 10-20%), so ideas are not cut in the middle
    - Chunking methods:
      - Fixed size and recursive character splitting: simple, good defaults
      - Semantic: starts a new chunk when the meaning changes
      - LLM-based: an LLM decides where to split
      - Context-aware: an LLM adds a short explanation to each chunk. A good first improvement
  - **Query parsing (before the search):** improve the prompt of the user
    - Query rewriting: an LLM makes the question clearer. Usually worth the cost
    - Named entity recognition (NER): finds names, places and dates, to use them as filters
    - HyDE: an LLM writes an imaginary answer, and we search for documents similar to it
  - **Reranking (after the search):** the fast search returns many docs (e.g. 20-100), a better model scores them again, and we keep the best 5-10
    - The scoring model is a cross-encoder or an LLM
- **Three ways to compare a prompt with a document:**
  - Bi-encoder: one vector for each, made separately. Fast, used for the first search
  - Cross-encoder: reads both together. The best quality, but slow, so only for reranking
  - ColBERT: one vector for each token. Almost as good as a cross-encoder and quite fast, but needs a lot of storage

#### LLMs and Answer Generation
- **How it works:** the LLM predicts the next token again and again. It writes probable text, not always true text
- **Sampling (how the next token is chosen):**
  - Temperature: low → safe and factual, high → creative. For RAG, keep it low
  - Top-k: choose only from the k most probable tokens
  - Top-p: choose from the top tokens until their probabilities reach p (adapts to how sure the model is)
  - Repetition penalty: repeats fewer words
  - Logit bias: makes specific tokens more or less likely, e.g. block bad words
- **Choosing an LLM:** quality, cost, speed, context window, training cutoff date
- **Prompt techniques:**
  - Template: system instructions + chat history + retrieved docs + question
  - In-context learning: add examples of good answers. We can also retrieve them from old conversations
  - Chain of thought: ask the LLM to think step by step
  - Reasoning models: think by themselves. Better on hard questions, but slower and more expensive. Give them clear goals, not many examples
  - Context pruning: keep only the last messages and the relevant docs
- **Reducing hallucinations (no perfect solution):**
  - RAG: "answer only from the documents, and say when the answer is not there"
  - Citations: ask for the sources, but check them, because the LLM can invent them too
  - Self-consistency: ask the same question many times and compare the answers. Expensive and not very reliable
- **Evaluation (RAGAS, LLM as a judge):**
  - Response relevancy: does it answer the question?
  - Faithfulness: is every claim supported by the documents?
  - User feedback (thumbs up/down) and A/B tests
- **Agentic RAG:** many LLM calls, each with one task. 
  - **Example:** prompt → router LLM (need to retrieve?)
    - No → LLM → response
    - Yes → retriever → relevant docs → evaluator LLM (good enough?)
      - No → search again
      - Yes → augmented prompt → LLM + citation LLM → response
  - **Workflow types:**
    - Sequential: prompt → parser LLM → rewriter LLM → citation LLM → response
    - Conditional: prompt → router LLM → one path (retriever, LLM or another agent) → response
    - Iterative: prompt → writer LLM ⇄ evaluator LLM (feedback, N times) → response
    - Parallel: prompt → orchestrator → many LLMs at the same time → synthesizer → response
- **RAG vs fine-tuning:** they can also work together
  - RAG: adds knowledge. Best when the information is private or changes often
  - Fine-tuning: changes how the model behaves. Best for one specific task or style

#### RAG in Production
- **Challenges:** more traffic, unpredictable questions, messy data (scans, images, no metadata), private information, and mistakes that cost money or reputation
- **Observability (see what happens inside):**
  - Trace: the full path of one question, step by step. Shows where the problem is
  - Metrics over time: latency, throughput, tokens, errors, answer quality
  - Experiments: A/B test every change, e.g. a new prompt or a reranker
  - Platforms: Phoenix (by Arize) and LangSmith for LLM steps, Datadog and Grafana for the servers
- **Evaluation:** check the whole system (is there a problem?) and each component (where is it?), using code (cheap), an LLM as a judge (in the middle) or people (expensive, but catch the most)
- **Custom dataset:** save real questions, retrieved docs and answers
  - Group them by topic to find the weak ones, e.g. refunds 92% correct, delays 58%
  - Use them to test every new version
- **Improvement loop:** observe real traffic → find failures → change one thing → test → repeat
- **Trade-offs (quality vs cost vs speed):**
  - Lower cost: smaller models, fewer docs, shorter prompts and answers, rarely used vectors on cheaper storage (costs come from LLMs and Vector DBs)
  - Lower latency: caching, a router that skips steps, smaller models, remove steps that do not help. Most of the delay comes from the LLM calls
  - Quantization: store the numbers of a model or vector with fewer bits (e.g. 16 → 8 or 4). Smaller, faster and cheaper, with a small loss of quality
- **Security:**
  - Login and access rights: each user finds only their own documents
  - Separate data for each client
  - Encrypt the text. Vectors can also reveal it, so protect them too
  - Local models, when the data must not leave the company
- **Multimodal RAG:** also searches images, slides and scanned PDFs. Needs an embedding model and an LLM that understand images, and much more storage

#### Full RAG Process
- **Indexing (before the questions, and when documents change):**
    1. Load the documents and clean the text
    2. Chunking: choose a method (fixed, recursive, semantic, LLM-based) and tune the size and overlap
    3. (optional) Context: an LLM adds a short explanation to each chunk
    4. Metadata: add source, page, date, category. Take them from the file, or let an LLM generate them
    5. Embeddings for semantic search + keyword index (BM25) for keyword search
    6. Save everything in the vector DB, with an HNSW index
- **Answering (every question):**
    1. (optional) Router: does the question need a search?
    2. Query parsing: rewrite the question
    3. Filters: an LLM or NER finds the metadata in the question, e.g. `{"department": "HR", "year": 2026}`
    4. Hybrid search: [keyword search + filters] and [semantic search + filters] → RRF → one list
    5. Reranking: score the top 20-100 docs again, keep the best 5-10
    6. (optional) Evaluator: are the docs good enough? If not, search again
    7. Augmented prompt: instructions + best docs + question
    8. LLM: answer + sources
- **Tuning:** use the evaluation metrics to choose chunk size, overlap, keyword/semantic weights and top-k

#### Evaluation Summary
- **Why evaluate:** a RAG has many parts, so checking only the final answer does not show which part failed
- **Where (evaluation scope):**
  - Component-level: evaluate the retriever and the LLM separately. Shows where the problem is
  - End-to-end: evaluate the whole system. Shows if there is a problem
- **How:**
  - Retriever: compare with the correct documents (ground truth) → precision, recall, MAP@K, MRR
  - LLM: use another LLM as a judge (RAGAS) → response relevancy, faithfulness, citation quality
  - System: use code → latency, throughput, tokens, cost, and user feedback → thumbs up/down
- **Error analysis:** collect the wrong answers and find which part failed:
  - The right document was not found → fix the retriever (chunking, search, reranking)
  - The document was found, but the answer is wrong → fix the prompt or the LLM
  - The answer is not in our documents → add the missing document

#### Development Process Summary
1. Build a simple RAG end to end: recursive chunks + hybrid search + a clear prompt
2. Write 10-20 real questions, with the correct documents and answers
3. Measure the retriever first, then the answer, then speed and cost
4. Look at the failed questions and find the weak component
5. Change one thing: chunking, query rewriting, reranking, prompt or model
6. Measure again, and keep the change only if it helps
7. After the launch, add real user questions to the test set and repeat

#### Key Takeaways
- If the retriever misses the document, the LLM cannot fix it
- Hybrid search + reranking is a strong setup for most projects
- Start simple. Every extra step must prove that it helps
- There is always a balance between quality, speed and cost
- RAG reduces hallucinations, but does not remove them. Show the sources
- For a few small files, a RAG is not needed

#### Examples
- **News assistant**
  - Question → keyword, semantic or hybrid search in BBC news → (optional) reranking → LLM answers with recent news
- **Chunking comparison**
  - The Pro Git book → different chunk sizes → same questions. Big chunks were better for general questions, small ones for specific questions
- **Clothing store chatbot**
  - Question → router LLM: FAQ or product?
  - **FAQ** → all the FAQs in the prompt → LLM → answer
  - **Product** → LLM: technical or creative? (sets temperature and top-p) → LLM writes the metadata as JSON → filters → semantic search + filters → top 20 products → LLM → answer with product IDs
- **Cheaper chatbot**
  - The same chatbot with shorter prompts, only the relevant FAQs, and simple semantic search instead of LLM filters → far fewer tokens. Traced with Phoenix

#### Course Link
- [Retrieval Augmented Generation (RAG), DeepLearning.AI](https://www.deeplearning.ai/courses/retrieval-augmented-generation)

---

### DSPy — Programmatic LLM Pipelines
#### Core Concepts
- DSPy: a framework for programming (not prompting) LLMs where one can define input/output contracts and DSPy generates and optimizes prompts automatically
- Signature: declarative class defining what the LLM should do (inputs, outputs, types, constraints) that replaces hand-written prompts
- Module: reusable building block that connects a Signature to the LLM (e.g., Predict, ChainOfThought, ReAct)
- Adapter: controls how DSPy formats the prompt for the LLM (e.g., default text, JSONAdapter for structured output)
- Optimizer: automatically improves prompts using training examples and evaluation metrics (e.g., MIPROv2)
- Framework-agnostic: not tied to LangChain, CrewAI, or AutoGen as it's a separate paradigm that can complement them

#### Why DSPy?
- No manual prompt engineering: define the signature, DSPy writes the prompt
- Automatic optimization: give it examples + a metric, it finds better prompts
- Modular and composable: build complex pipelines from simple signatures
- Reproducible: programs can be saved, loaded, and versioned

#### Examples
- Sentiment classifier (Signature + Predict + ChainOfThought)
- Celebrity guessing game (custom Module with multi-turn interaction and reflection)
- Airline customer service agent (ReAct with tools: flight search, booking, cancellation, ticket filing)
- RAG agent with Wikipedia search (ReAct + MIPROv2 optimizer + evaluation)

#### Tools & Tracing
- MLflow: autolog traces for debugging ReAct agent steps (thoughts, tools, observations)
- ColBERTv2: retrieval tool for Wikipedia search in RAG pipeline

---

### Tools & Platforms
- Tavily search tool 
- frameworks: LangChain, LangGraph, CrewAI, Autogen, DSPy
- Together.ai  
- Weaviate  
- Chroma  
- Phoenix  

---

### Key References
- DeepLearning.AI: https://www.deeplearning.ai  
- LangChain: https://python.langchain.com  
- LangGraph: https://langchain-ai.github.io/langgraph  
- CrewAI: https://docs.crewai.com  
- AutoGen: https://microsoft.github.io/autogen  
- Chroma: https://docs.trychroma.com  
- Weaviate: https://weaviate.io/developers/weaviate   
- Together.ai: https://together.ai
- Phoenix: https://phoenixmonitoring.ai
- OpenAI: https://platform.openai.com/docs/models
- Tavily: https://tavily.com
- DSPy: https://dspy.ai/
- Databricks: https://www.databricks.com/

---
