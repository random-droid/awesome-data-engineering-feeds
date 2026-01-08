# Awesome Data Engineering RSS Feeds [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Curated RSS feeds for data platform engineers, backend engineers transitioning to data, and infrastructure-focused data engineers.

Maintained by a Staff Software Engineer with 15+ years in backend engineering, distributed systems, and platform engineering, now focused on data platforms. This list powers an [AI-powered reading assistant](https://your-portfolio-url.com) that processes ~1,000 articles daily.

**Why this list is different:** Most data engineering lists focus purely on analytics tools. This list covers the **full stack**:
- ✅ Data pipelines (Python, Airflow, Spark, Databricks)
- ✅ Backend systems (Python, Java, microservices, distributed systems)  
- ✅ Infrastructure (Kubernetes, databases, service mesh)
- ✅ ML operations (MLOps, model deployment)

**Perfect for:**
- Backend engineers transitioning to data engineering
- Data engineers who manage infrastructure
- Platform engineers building data platforms
- Anyone who needs to understand data systems end-to-end

The data engineering landscape produces overwhelming content. This curated collection focuses on signal over noise—feeds that provide technical depth, practical insights, and keep you current without drowning in marketing fluff.

## Contents

- [Quick Start](#quick-start)
- [Data Engineering](#data-engineering)
- [Backend Engineering & Distributed Systems](#backend-engineering--distributed-systems)
- [Databases & Storage](#databases--storage)
- [MLOps & AI Engineering](#mlops--ai-engineering)
- [Platform Engineering & Cloud Native](#platform-engineering--cloud-native)
- [Streaming & Real-Time Data](#streaming--real-time-data)
- [Infrastructure as Code](#infrastructure-as-code)
- [Company Engineering Blogs](#company-engineering-blogs)
- [Individual Bloggers](#individual-bloggers)
- [Newsletters & Curated Content](#newsletters--curated-content)
- [Learning Resources](#learning-resources)
- [How to Use This List](#how-to-use-this-list)
- [Contributing](#contributing)

## Quick Start

**Import all feeds at once:** Download the [OPML file](feeds.opml) and import into your RSS reader (Inoreader, Feedly, NewsBlur, etc.)

**Or browse by category below** and subscribe to individual feeds that interest you.

---

## Data Engineering

Feeds focused on data pipelines, data warehouses, analytics engineering, and modern data platforms.

- [Databricks Blog](https://www.databricks.com/blog) - Apache Spark, Delta Lake, Unity Catalog, and data lakehouse architecture. Essential for modern data engineering. 
  - 📅 Updates: 2-3x/week | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://www.databricks.com/blog/rss.xml`

- [dbt Blog](https://www.getdbt.com/blog) - Analytics engineering, data transformation, and the metrics layer. Pioneering the analytics engineer role.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://www.getdbt.com/blog/rss.xml`

- [Locally Optimistic](https://locallyoptimistic.com/) - Community blog on data in production. Real-world experiences from data leaders across industries.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://locallyoptimistic.com/rss/`

- [The Data Engineering Podcast](https://www.dataengineeringpodcast.com/) - In-depth interviews with data engineering practitioners building production systems.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://www.dataengineeringpodcast.com/feed/`

- [Seattle Data Guy](https://seattledataguy.substack.com/) - Practical tutorials, career advice, and data engineering fundamentals. Great for learning.
  - 📅 Updates: 2x/week | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://seattledataguy.substack.com/feed`

- [Modern Data 101](https://moderndata101.substack.com/) - Modern data stack trends, tools, and practices.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://moderndata101.substack.com/feed`

- [MotherDuck Blog](https://motherduck.com/blog) - DuckDB, serverless analytics, and modern OLAP database architecture.
  - 📅 Updates: 2x/month | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://motherduck.com/blog/rss.xml`

- [ClickHouse Blog](https://clickhouse.com/blog) - OLAP databases, real-time analytics, and columnar storage at scale.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://clickhouse.com/blog/rss`

- [Snowflake Blog](https://www.snowflake.com/blog/) - Data warehouse architecture, data sharing, and cloud data platforms.
  - 📅 Updates: 3x/week | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.snowflake.com/blog/rss/`

- [Trino Blog](https://trino.io/blog/) - Distributed SQL query engine, data federation, and query optimization.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://trino.io/blog/rss.xml`

- [Data Engineering Weekly](https://www.dataengineeringweekly.com/) - Curated newsletter highlighting the best data engineering articles each week.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.dataengineeringweekly.com/feed.xml`

---

## Backend Engineering & Distributed Systems

Feeds on backend architectures, microservices, distributed systems theory, and the infrastructure that data pipelines run on. Essential for data platform engineers.

### Python Ecosystem

Python is the primary language for modern data engineering. These feeds cover Python fundamentals, best practices, and data-focused applications.

- [Real Python](https://realpython.com/) - Comprehensive Python tutorials, best practices, and deep dives. Essential for Python developers at all levels.
  - 📅 Updates: 2-3x/week | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://realpython.com/atom.xml`

- [Talk Python Podcast](https://talkpython.fm/) - Weekly Python podcast with industry practitioners. Deep technical discussions on Python in production.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://talkpython.fm/episodes/rss`

- [Python Bytes Podcast](https://pythonbytes.fm/) - Weekly Python news and headlines. Quick 30-minute format covering what's new in Python.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://pythonbytes.fm/episodes/rss`

- [Planet Python](https://planetpython.org/) - Aggregator of Python blogs from the community. Curated feed of quality Python content.
  - 📅 Updates: Daily | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://planetpython.org/rss20.xml`

- [Full Stack Python](https://www.fullstackpython.com/blog.html) - Python web development, deployment, and best practices. Great for building data APIs.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.fullstackpython.com/feed`

- [ArjanCodes](https://www.arjancodes.com/blog) - Python software design, architecture patterns, and clean code. Excellent for writing maintainable data pipelines.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://www.arjancodes.com/blog/rss.xml`

- [Towards Data Science](https://towardsdatascience.com/) - Data science, ML, and analytics with Python. Large community publication on Medium.
  - 📅 Updates: Daily | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://towardsdatascience.com/feed`

- [KDnuggets](https://www.kdnuggets.com/) - Data science, ML, and AI news. One of the oldest and most respected data science communities.
  - 📅 Updates: Daily | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.kdnuggets.com/feed`

- [PyBites](https://pybit.es/) - Python challenges, code patterns, and best practices. Strong focus on practical Python skills.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://pybit.es/feeds/all.rss.xml`

- [Mouse Vs Python](https://www.blog.pythonlibrary.org/) - Python tutorials, book reviews, and library deep dives. Great for discovering Python tools.
  - 📅 Updates: 2x/week | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.blog.pythonlibrary.org/feed/`

### Java Ecosystem

- [Baeldung](https://www.baeldung.com/) - Comprehensive Java tutorials, Spring Framework, microservices patterns, and REST APIs. Practical and example-driven.
  - 📅 Updates: Daily | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.baeldung.com/feed/`

- [Inside Java](https://inside.java/) - Official Java news from Oracle. JEPs, performance improvements, new language features, and JVM internals.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://inside.java/rss.xml`

- [Foojay](https://foojay.io/) - Friends of OpenJDK community. Java ecosystem news, library updates, and community perspectives.
  - 📅 Updates: 2-3x/week | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://foojay.io/feed/`

- [Spring Blog](https://spring.io/blog) - Official Spring Framework updates, guides, best practices, and release announcements.
  - 📅 Updates: 3x/week | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://spring.io/blog.atom`

- [Vlad Mihalcea](https://vladmihalcea.com/) - Hibernate, JPA, JDBC, and database performance tuning for Java applications. Deep technical content.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://vladmihalcea.com/feed/`

### Microservices & Service Architecture

- [Microservices.io](https://microservices.io/) - Chris Richardson's authoritative patterns for microservices architecture, event-driven systems, and SAGA pattern.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://microservices.io/feed.xml`

- [High Scalability](http://highscalability.com/) - Case studies of systems at scale. How companies like Netflix, Uber, and Pinterest architect their platforms.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `http://highscalability.com/rss.xml`

- [Istio Blog](https://istio.io/latest/blog/) - Service mesh patterns, microservices networking, traffic management, and observability.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://istio.io/latest/blog/index.xml`

- [Linkerd Blog](https://linkerd.io/blog/) - Lightweight service mesh alternative. Simpler than Istio, focused on reliability and performance.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://linkerd.io/blog/index.xml`

### Distributed Systems Theory

*Note: Distributed Systems feeds moved here from separate section for better organization*

- [Martin Kleppmann](https://martin.kleppmann.com/) - Author of "Designing Data-Intensive Applications." Distributed systems research and theory.
  - 📅 Updates: Quarterly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://martin.kleppmann.com/feed.xml`

- [Marc Brooker's Blog](https://brooker.co.za/blog/) - AWS VP on distributed systems, formal methods, reliability engineering, and large-scale systems.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://brooker.co.za/blog/rss.xml`

- [All Things Distributed](https://www.allthingsdistributed.com/) - Werner Vogels (AWS CTO) on distributed systems architecture and cloud computing.
  - 📅 Updates: Quarterly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://www.allthingsdistributed.com/atom.xml`

- [Jepsen / Aphyr](https://aphyr.com/) - Kyle Kingsbury's distributed systems testing, consistency analysis, and breaking databases.
  - 📅 Updates: Occasional | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://aphyr.com/rss`

- [The Morning Paper](https://blog.acolyer.org/) - Adrian Colyer's summaries of CS research papers. *Note: Paused but archive is gold.*
  - 📅 Updates: Archive | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://blog.acolyer.org/feed/`

- [Murat Demirbas](http://muratbuffalo.blogspot.com/) - Distributed systems professor, paper reviews, and research insights.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `http://muratbuffalo.blogspot.com/feeds/posts/default`

---

## Databases & Storage

Deep dives into database internals, performance tuning, query optimization, and data storage systems.

### PostgreSQL

- [PostgreSQL Blog](https://www.postgresql.org/) - Official Postgres news, releases, and community updates.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://www.postgresql.org/rss/news.rss`

- [Cybertec PostgreSQL Blog](https://www.cybertec-postgresql.com/) - Advanced Postgres tuning, replication, high availability, and internals.
  - 📅 Updates: 2x/week | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://www.cybertec-postgresql.com/feed/`

- [Crunchy Data Blog](https://www.crunchydata.com/blog) - Postgres at scale, cloud deployments, operators, and container-based Postgres.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.crunchydata.com/blog/rss.xml`

### MySQL & Performance

- [Percona Blog](https://www.percona.com/blog/) - MySQL and MongoDB performance, optimization, and high availability.
  - 📅 Updates: 3x/week | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.percona.com/blog/feed/`

### Database Internals

- [Use The Index, Luke](https://use-the-index-luke.com/blog) - SQL indexing, query performance, and optimization across databases.
  - 📅 Updates: Quarterly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://use-the-index-luke.com/blog/feed`

*Note: OLAP databases (ClickHouse, Snowflake, etc.) are in the Data Engineering section above.*

---

Feeds covering machine learning operations, ML infrastructure, LLM applications, and production ML systems.

- [Eugene Yan](https://eugeneyan.com/) - Applied ML, recommendation systems, and ML in production. Former Amazon/Lazada ML engineer.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://eugeneyan.com/feed.xml`

- [Chip Huyen](https://huyenchip.com/) - ML systems design, MLOps, and real-time ML. Author of "Designing Machine Learning Systems."
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://huyenchip.com/feed.xml`

- [MLOps Community](https://mlops.community/) - Best practices, case studies, and tools for operationalizing ML.
  - 📅 Updates: 2-3x/week | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://mlops.community/feed/`

- [Made With ML](https://madewithml.com/) - Production ML, MLOps, and building ML products that scale.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://madewithml.com/rss.xml`

- [Hugging Face Blog](https://huggingface.co/blog) - Transformers, LLMs, diffusion models, and open-source AI.
  - 📅 Updates: 2-3x/week | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://huggingface.co/blog/feed.xml`

- [OpenAI Blog](https://openai.com/blog) - AI research, GPT models, and frontier AI systems.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://openai.com/blog/rss.xml`

- [Latent Space](https://www.latent.space/) - AI engineering podcast and newsletter. Practical insights on building with LLMs.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://www.latent.space/feed`

- [Neptune.ai Blog](https://neptune.ai/blog) - Experiment tracking, model registry, and ML metadata management.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://neptune.ai/blog/rss.xml`

- [Weights & Biases Blog](https://wandb.ai/blog) - ML experiment tracking, model versioning, and collaborative ML.
  - 📅 Updates: 2x/week | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://wandb.ai/blog/rss.xml`

- [Evidently AI Blog](https://www.evidentlyai.com/blog) - ML observability, model monitoring, and data drift detection.
  - 📅 Updates: 2x/month | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.evidentlyai.com/blog/rss`

---

## Platform Engineering & Cloud Native

Feeds on Kubernetes, infrastructure automation, DevOps, SRE, and building developer platforms.

- [Kubernetes Blog](https://kubernetes.io/blog/) - Official K8s updates, features, and best practices.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://kubernetes.io/feed.xml`

- [CNCF Blog](https://www.cncf.io/blog/) - Cloud Native Computing Foundation ecosystem updates.
  - 📅 Updates: Daily | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.cncf.io/feed/`

- [The New Stack](https://thenewstack.io/) - Cloud native, containers, microservices, and platform engineering.
  - 📅 Updates: Daily | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://thenewstack.io/feed/`

- [Honeycomb Blog](https://www.honeycomb.io/blog) - Observability, distributed tracing, and debugging production systems. Co-founded by Charity Majors.
  - 📅 Updates: 2x/week | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://www.honeycomb.io/blog/rss.xml`

- [Platform Engineering](https://platformengineering.org/blog) - Building internal developer platforms and improving developer experience.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://platformengineering.org/blog/rss.xml`

- [Grafana Labs Blog](https://grafana.com/blog/) - Monitoring, visualization, and observability stack.
  - 📅 Updates: 2x/week | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://grafana.com/blog/index.xml`

- [Last Week in AWS](https://www.lastweekinaws.com/) - AWS news, cost optimization, and cloud infrastructure with humor. By Corey Quinn.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://www.lastweekinaws.com/feed/`

---

## Streaming & Real-Time Data

Feeds on stream processing, event-driven architectures, Kafka, and real-time analytics.

- [Confluent Blog](https://www.confluent.io/blog/) - Apache Kafka, stream processing, and event-driven architecture.
  - 📅 Updates: 2-3x/week | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://www.confluent.io/blog/feed/`

- [Apache Flink Blog](https://flink.apache.org/blog/) - Stream processing, stateful computations, and real-time analytics.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://flink.apache.org/blog/feed.xml`

- [RisingWave](https://risingwave.com/blog/) - Streaming databases and continuous SQL queries.
  - 📅 Updates: 2x/month | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://risingwave.com/blog/rss.xml`

- [Materialize Blog](https://materialize.com/blog/) - Streaming SQL, incremental view maintenance, and real-time data warehousing.
  - 📅 Updates: 2x/month | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://materialize.com/blog/rss.xml`

- [Tinybird Blog](https://www.tinybird.co/blog) - Real-time analytics APIs, low-latency data platforms.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.tinybird.co/blog-posts/rss.xml`

---

## Infrastructure as Code

Feeds on Terraform, infrastructure automation, configuration management, and cloud resource provisioning.

- [HashiCorp Blog](https://www.hashicorp.com/blog) - Terraform, Vault, Consul, and infrastructure as code best practices.
  - 📅 Updates: 2-3x/week | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.hashicorp.com/blog/feed.xml`

- [Pulumi Blog](https://www.pulumi.com/blog/) - Infrastructure as code using real programming languages (TypeScript, Python, Go).
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.pulumi.com/blog/rss.xml`

- [env0 Blog](https://www.env0.com/blog) - Infrastructure as code automation, Terraform management, and IaC governance.
  - 📅 Updates: 2x/month | 📊 Quality: ⭐⭐⭐
  - RSS: `https://www.env0.com/blog/rss.xml`

---

## Distributed Systems

*Note: This section has been merged into "Backend Engineering & Distributed Systems" above for better organization.*

---

## Company Engineering Blogs

Engineering blogs from tech companies building at scale.

- [Netflix Tech Blog](https://netflixtechblog.com/) - Microservices, chaos engineering, data pipelines, and streaming at scale.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://netflixtechblog.com/feed`

- [Uber Engineering](https://www.uber.com/blog/engineering/) - Large-scale data systems, real-time analytics, and platform engineering.
  - 📅 Updates: 2x/week | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://www.uber.com/en-BG/blog/engineering/rss/`

- [Slack Engineering](https://slack.engineering/) - Real-time messaging infrastructure, databases, and developer tools.
  - 📅 Updates: 2x/month | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://slack.engineering/feed`

- [GitHub Engineering](https://github.blog/engineering/) - Git infrastructure, database migrations, and developer experience.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://github.blog/engineering/feed/`

- [Cloudflare Blog](https://blog.cloudflare.com/) - Edge computing, CDN, DDoS mitigation, and network performance.
  - 📅 Updates: Daily | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://blog.cloudflare.com/rss/`

- [AWS Compute Blog](https://aws.amazon.com/blogs/compute/) - Lambda, ECS, EC2, and serverless architecture patterns.
  - 📅 Updates: 3x/week | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://aws.amazon.com/blogs/compute/feed/`

- [Google Cloud Platform Blog](https://cloud.google.com/blog) - GCP services, BigQuery, and cloud architecture.
  - 📅 Updates: Daily | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://cloudblog.withgoogle.com/rss/`

- [Stripe Engineering](https://stripe.com/blog/engineering) - Payment infrastructure, API design, and reliability engineering.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://stripe.com/blog/feed.rss`

- [LinkedIn Engineering](https://engineering.linkedin.com/blog) - Data infrastructure, AI/ML at scale, and social networks.
  - 📅 Updates: 2x/week | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://engineering.linkedin.com/blog.rss.html`

- [Airbnb Engineering](https://medium.com/airbnb-engineering) - Data science, ML, and infrastructure at scale.
  - 📅 Updates: 2x/month | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://medium.com/feed/airbnb-engineering`

---

## Individual Bloggers

Personal blogs from exceptional engineers and thought leaders.

### Systems & Performance

- [Dan Luu](https://danluu.com/) - Systems performance, latency analysis, and hardware-software interaction. Essential reading.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://danluu.com/atom.xml`

- [Brendan Gregg](https://www.brendangregg.com/blog/) - Performance engineering, profiling, flame graphs, and eBPF.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://www.brendangregg.com/blog/rss.xml`

- [Julia Evans](https://jvns.ca/) - Systems debugging, networking, and making hard things accessible. Creator of Wizard Zines.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://jvns.ca/atom.xml`

- [Denis Bakhvalov](https://easyperf.net/) - CPU performance, compiler optimizations, and low-level performance tuning.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://easyperf.net/feed.xml`

- [Daniel Lemire](https://lemire.me/blog/) - Algorithms, performance optimization, and software engineering research.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://lemire.me/blog/feed/`

### Software Engineering & Leadership

- [Simon Willison](https://simonwillison.net/) - Python, LLMs, datasette, and AI applications. Creator of Datasette.
  - 📅 Updates: Daily | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://simonwillison.net/atom/everything/`

- [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/) - Gergely Orosz on engineering culture, big tech, and career growth.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://newsletter.pragmaticengineer.com/feed`

- [Martin Fowler](https://martinfowler.com/) - Software architecture, refactoring, and agile development.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://martinfowler.com/feed.atom`

- [Chelsea Troy](https://chelseatroy.com/) - Software maintenance, technical leadership, and code comprehension.
  - 📅 Updates: Monthly | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://chelseatroy.com/feed/`

- [Coding Horror](https://blog.codinghorror.com/) - Jeff Atwood (Stack Overflow co-founder) on programming and software design.
  - 📅 Updates: Occasional | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://blog.codinghorror.com/rss/`

### Containers, Security & Infrastructure

- [Jessie Frazelle](https://blog.jessfraz.com/) - Containers, security, and systems programming.
  - 📅 Updates: Occasional | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://blog.jessfraz.com/index.xml`

- [Cindy Sridharan](https://copyconstruct.medium.com/) - Distributed systems, observability, and testing in production.
  - 📅 Updates: Quarterly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://copyconstruct.medium.com/feed`

---

## Newsletters & Curated Content

High-quality newsletters and curated content aggregators.

- [Hacker News](https://news.ycombinator.com/) - Tech news and discussion from the startup community.
  - 📅 Updates: Continuous | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://news.ycombinator.com/rss` or `https://hnrss.org/best` (top stories only)

- [TLDR Newsletter](https://tldr.tech/) - Daily tech news digest in 5 minutes.
  - 📅 Updates: Daily | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://www.tldrnewsletter.com/rss`

- [ByteByteGo](https://blog.bytebytego.com/) - Alex Xu's system design newsletter and diagrams.
  - 📅 Updates: Weekly | 📊 Quality: ⭐⭐⭐⭐⭐
  - RSS: `https://blog.bytebytego.com/feed`

- [Quastor](https://blog.quastor.org/) - System design case studies from big tech companies.
  - 📅 Updates: 3x/week | 📊 Quality: ⭐⭐⭐⭐
  - RSS: `https://rss.beehiiv.com/feeds/nczRb4PQ6t.xml`

- [Techpresso](https://www.dupple.com/techpresso) - Daily tech news summary.
  - 📅 Updates: Daily | 📊 Quality: ⭐⭐⭐
  - RSS: `https://www.dupple.com/techpresso-archives/rss.xml`

---

## Learning Resources

While this list focuses on RSS feeds for staying current with ongoing developments, here are exceptional university courses and resources for deep technical learning:

### University Courses

**Data Systems & Databases:**

- **[CMU 15-445: Intro to Database Systems](https://15445.courses.cs.cmu.edu/)** - Andy Pavlo's legendary database fundamentals course. Query processing, storage, indexing, and transactions. Start here for DB internals. 
  - 📺 [YouTube Playlist](https://www.youtube.com/playlist?list=PLSE8ODhjZXjbohkNBWQs_otTrBTrjyohi)

- **[CMU 15-721: Advanced Database Systems](https://15721.courses.cs.cmu.edu/)** - Advanced topics in database internals. OLAP systems, in-memory databases, query optimization. Essential for understanding modern data warehouses.
  - 📺 [YouTube Playlist](https://www.youtube.com/playlist?list=PLSE8ODhjZXjaKScG3l0nuOiDTTqpfnWFf)

- **[Stanford CS246: Mining Massive Datasets](http://web.stanford.edu/class/cs246/)** - MapReduce, Spark, large-scale data processing algorithms. Link analysis, clustering, and dimensionality reduction.

**Distributed Systems:**

- **[MIT 6.824: Distributed Systems](https://pdos.csail.mit.edu/6.824/)** - Robert Morris's legendary course. Raft consensus, fault tolerance, distributed transactions. Required reading for serious distributed systems work.
  - 📺 [YouTube Playlist](https://www.youtube.com/playlist?list=PLrw6a1wE39_tb2fErI4-WkMbsvGQk9_UB)

- **[Martin Kleppmann's Distributed Systems Course](https://www.youtube.com/playlist?list=PLeKd45zvjcDFUEv_ohr_HdUFe97RItdiB)** - Author of "Designing Data-Intensive Applications." Consistency, replication, consensus algorithms.

**AI & ML Systems:**

- **[UC Berkeley CS294: AI Agents](https://rdi.berkeley.edu/llm-agents/)** - LLM agents, agentic systems, and autonomous AI. Cutting-edge research from 2024-2025.
  - 📺 [YouTube Playlist](https://www.youtube.com/playlist?list=PLS01nW3RtgopsNLeM936V4TNSsvvVglLc)

- **[Stanford CS329S: Machine Learning Systems Design](https://stanford-cs329s.github.io/)** - ML in production, deployment patterns, monitoring, and MLOps. Chip Huyen's course.

- **[Full Stack Deep Learning](https://fullstackdeeplearning.com/)** - End-to-end ML systems. From problem framing to deployment and monitoring.

**Data Engineering:**

- **[DataTalks.Club Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp)** - Free hands-on course covering modern data stack: dbt, Airflow, Spark, cloud warehouses.

### Books (For Deep Dives)

- **Designing Data-Intensive Applications** - Martin Kleppmann (The data engineering bible)
- **Database Internals** - Alex Petrov (How databases work under the hood)
- **Fundamentals of Data Engineering** - Joe Reis & Matt Housley (Modern data eng practices)
- **Streaming Systems** - Tyler Akidau et al. (Stream processing concepts)

### Research Papers

- **[The Morning Paper Archive](https://blog.acolyer.org/)** - 1,000+ CS paper summaries by Adrian Colyer
- **[Papers We Love](https://paperswelove.org/)** - Community repository of academic CS papers
- **[Google Research Publications](https://research.google/pubs/)** - MapReduce, Spanner, Bigtable, etc.

*Note: These are learning resources, not RSS feeds. Bookmark for structured deep dives alongside the RSS feeds above for staying current.*

---

## How to Use This List

### Option 1: Manual Subscription
Browse categories above and subscribe to individual feeds in your RSS reader.

### Option 2: Import OPML File
1. Download [`feeds.opml`](feeds.opml)
2. Import into your RSS reader:
   - **Inoreader**: Settings → Import/Export → Import from OPML
   - **Feedly**: Add Content → Import OPML
   - **NewsBlur**: Import → Upload OPML file
   - **Any RSS reader**: Look for Import/OPML option

### Option 3: AI-Powered Curation
Use my [Content Intelligence Platform](https://your-portfolio-url.com) that:
- Analyzes all these feeds (~1,000 articles/day)
- Scores each by personal relevance (0-100)
- Assesses quality signal (validated vs emerging)
- Surfaces top 10-20 articles daily
- Provides conversational interface to ask "What should I read about Kubernetes?"

**Time saved:** 30 minutes/day → 5 minutes/day

---

## Curation Criteria

Feeds are included based on:

✅ **Technical Depth** - Deep technical content, not marketing fluff  
✅ **Regular Updates** - Active within last 3 months  
✅ **Practitioner Focus** - Written by people building real systems  
✅ **Signal-to-Noise** - High value per article, not quantity over quality  
✅ **Relevance** - Directly applicable to data/platform/ML engineering

Feeds are removed if they:

❌ Become inactive (no posts in 6+ months)  
❌ Shift to marketing/promotional content  
❌ Decrease in quality or technical depth  
❌ No longer relevant to data engineering

---

## Contributing

**Suggestions welcome!** Know a great feed that's missing?

1. Check that it meets the [curation criteria](#curation-criteria)
2. Verify it's been active in the last 3 months
3. Open a pull request or issue with:
   - Feed name and URL
   - RSS feed URL
   - Why it's valuable (1-2 sentences)
   - Suggested category

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

---

## Related Resources

- [awesome-data-engineering](https://github.com/igorbarinov/awesome-data-engineering) - Tools and resources for data engineering
- [awesome-mlops](https://github.com/visenger/awesome-mlops) - MLOps tools and practices
- [awesome-kubernetes](https://github.com/ramitsurana/awesome-kubernetes) - Kubernetes resources

---

## About

**Maintained by:** [@yourusername](https://github.com/yourusername)  
**Experience:** Staff Software Engineer, 15+ years in backend and distributed systems  
**Portfolio:** [Content Intelligence Platform](https://your-portfolio-url.com)  
**Blog:** [Medium @random.droid](https://medium.com/@random.droid)

This list powers my daily workflow. Every morning, my AI assistant processes these ~1,000 articles and surfaces the most relevant content. I'm sharing the input sources to help others discover quality content.

**Last Updated:** January 2026

---

## Statistics

- **Total Feeds:** 106 RSS feeds
- **Categories:** 11
- **Articles/Day:** ~1,200+
- **Curated Output:** 10-20/day via AI
- **Time Saved:** 25 minutes/day
- **Languages Covered:** Python, Java, SQL, and more

---

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the author has waived all copyright and related rights to this work.

---

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/awesome-data-engineering-feeds&type=Date)](https://star-history.com/#yourusername/awesome-data-engineering-feeds&Date)

---

**Found this useful? Give it a ⭐ and share with your team!**
