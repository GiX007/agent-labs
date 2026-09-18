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
- **Degrees of autonomy:** workflows where the LLM uses fewer tools have higher autonomy, while tool-dependent workflows have lower autonomy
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
#### Why RAG?
- Private data  
- Real-time info  
- Lower cost (computational and context size)
- Better accuracy
- Fewer hallucinations  

#### RAG Components
- Retriever: fetch relevant docs from knowledge base
- (optional) Compressor: reduce doc size while retaining info
- (optional) Evaluator: assess doc relevance/quality
- Knowledge base: vector DB, SQL DB, NoSQL DB, file system, APIs
- RAG system = Retriever + (optional) Compressor + (optional) Evaluator + knowledge base → relevant docs
- Process: User query → RAG system → augmented prompt → LLM → answer
- Types of RAG systems: simple RAG, RAG with compression, RAG with evaluation, agentic RAG
#### Agentic RAG
- prompt → Router LLM → [KB → Retriever → relevant docs → LLM evaluator] → augmented prompt → LLM + Citations → response

#### Retrieval Methods 
- Keyword search: TF-IDF, BM25  
- Semantic search: embeddings  
- Metadata filtering (not a search by itself)  
- Hybrid search: (keyword search + filtering) + (semantic search + filtering) → combined results (RRF)

#### Retriever Evaluation
- Precision, recall  
- Top-k, mAP, MRR

#### Retriever Optimizations
- Query rewriting (prompt → llm query rewriter → optimized query → retriever → parser) 
- Cross-encoder reranking (produce optimal doc order)

#### Production
- Latency, throughput  
- Memory & compute usage 
- Monitoring (Phoenix) output quality, retriever performance, system health, user satisfaction
- Feedback loops for continuous improvement, cost management, security, privacy, versioning, testing and validation, deployment (blue/green, canary releases)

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
