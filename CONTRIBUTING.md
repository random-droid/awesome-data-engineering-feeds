# Contributing Guidelines

First off, thank you for considering contributing to this curated list! 🎉

The goal is to maintain a high-quality, focused collection of RSS feeds that provide genuine value to data engineering, MLOps, and platform engineering professionals.

## How to Contribute

### Suggesting a New Feed

1. **Check if it already exists** - Search the README to make sure it's not already included
2. **Verify it meets criteria** - See [Curation Criteria](#curation-criteria) below
3. **Open an issue or PR** - Provide the information listed below

### Information Required

When suggesting a feed, please provide:

```markdown
**Feed Name:** [Name]
**Category:** [Data Engineering | MLOps | Platform Engineering | etc.]
**Website:** https://example.com
**RSS URL:** https://example.com/feed.xml
**Why it's valuable:** 1-2 sentences explaining what makes this feed worth following
**Update frequency:** Weekly | Daily | Monthly | etc.
**Last post date:** YYYY-MM-DD
```

### Pull Request Process

1. Fork the repository
2. Add your feed to the appropriate section in README.md
3. Follow the existing format:
   ```markdown
   - [Feed Name](https://example.com) - Description of what makes it valuable.
     - 📅 Updates: Frequency | 📊 Quality: ⭐⭐⭐⭐
     - RSS: `https://example.com/feed.xml`
   ```
4. Add the feed to `feeds.opml` in the correct category
5. Submit your pull request with a clear description
6. Wait for review (usually within 2-3 days)

### Reporting Issues

Found a broken feed? Notice declining quality? Please open an issue with:

- Feed name
- Issue description (dead link, quality decline, etc.)
- Evidence (screenshot, last post date, etc.)

---

## Curation Criteria

Feeds are evaluated on these criteria:

### ✅ Must Have

1. **Technical Depth**
   - Goes beyond surface-level content
   - Includes implementation details, code examples, or architectural insights
   - Written by practitioners building real systems

2. **Active Maintenance**
   - Posted within last 3 months
   - Consistent publishing schedule
   - Not abandoned or on indefinite hiatus

3. **Practitioner Focus**
   - Written by engineers working in the field
   - Based on real-world experience
   - Not purely academic or theoretical

4. **Relevance**
   - Directly applicable to data/platform/ML engineering
   - Useful for practitioners at various skill levels
   - Covers technology actually used in production

5. **Signal-to-Noise Ratio**
   - High value per article
   - Not overwhelming in volume
   - Quality over quantity

### ❌ Exclusions

Feeds are NOT accepted if they:

1. **Marketing-Heavy**
   - Primarily product promotion
   - Lots of "Top 10" listicles
   - Content written by marketing team, not engineers

2. **Inactive**
   - No posts in 6+ months
   - Abandoned projects
   - On indefinite hiatus

3. **Low Quality**
   - Superficial content
   - Frequent inaccuracies
   - Poor writing quality

4. **Off-Topic**
   - General business/startup content
   - Frontend/mobile development (unless infrastructure-related)
   - Non-technical content

5. **Overwhelming Volume**
   - 5+ posts per day
   - Newsletter aggregators (unless highly curated)
   - Automated content

### ⭐ Quality Ratings

We use a 5-star quality rating system:

- ⭐⭐⭐⭐⭐ **Must-read** - Essential for staying current. Exceptional quality.
- ⭐⭐⭐⭐ **High quality** - Consistently valuable. Strong technical depth.
- ⭐⭐⭐ **Good** - Useful content. Worth following if interested in the topic.
- ⭐⭐ **Occasional** - Some good posts, but inconsistent quality.
- ⭐ **Low priority** - Consider removing.

---

## Categories

Feeds should fit into one of these categories:

1. **Data Engineering** - Data pipelines, warehouses, lakes, analytics
2. **MLOps & AI Engineering** - ML infrastructure, LLMs, production ML
3. **Platform Engineering & Cloud Native** - Kubernetes, DevOps, infrastructure
4. **Streaming & Real-Time Data** - Kafka, Flink, stream processing
5. **Distributed Systems** - Consensus, consistency, system design
6. **Company Engineering Blogs** - Tech company blogs
7. **Individual Bloggers** - Personal blogs from practitioners
8. **Newsletters & Curated Content** - Aggregators and curated newsletters

If a feed doesn't fit these categories, it's probably not a good fit for this list.

---

## Examples

### ✅ Good Suggestions

**Example 1:**
```markdown
**Feed Name:** Databricks Blog
**Category:** Data Engineering
**Website:** https://www.databricks.com/blog
**RSS URL:** https://www.databricks.com/blog/rss.xml
**Why it's valuable:** Leading content on Apache Spark, Delta Lake, and 
modern data lakehouse architecture. Written by engineers building the platform.
**Update frequency:** 2-3x per week
**Last post date:** 2026-01-03
```
**Why it's good:** Highly relevant, active, technical depth, practitioner-focused.

**Example 2:**
```markdown
**Feed Name:** Eugene Yan's Blog
**Category:** MLOps & AI Engineering
**Website:** https://eugeneyan.com
**RSS URL:** https://eugeneyan.com/feed.xml
**Why it's valuable:** Deep dives on applied ML, recommendation systems, 
and production ML from an experienced ML engineer.
**Update frequency:** Monthly
**Last post date:** 2025-12-15
```
**Why it's good:** High quality individual blogger, practical focus, real-world experience.

### ❌ Poor Suggestions

**Example 1:**
```markdown
**Feed Name:** DataTech News Daily
**RSS URL:** https://datatechnews.com/feed
**Why:** Covers all the latest data news
```
**Why it's poor:**
- No evidence of technical depth
- Might be aggregated/curated news (redundant)
- No information about authorship
- Generic description
- Likely high volume, low signal

**Example 2:**
```markdown
**Feed Name:** John's Tech Blog
**RSS URL:** https://johnstechblog.wordpress.com/feed
**Why:** He posts about data sometimes
```
**Why it's poor:**
- Too broad/unfocused
- No evidence of expertise
- Inconsistent topic coverage
- Generic personal blog

---

## Review Process

1. **Submission** - Issue or PR submitted
2. **Initial Review** (1-2 days) - Maintainer checks basic criteria
3. **Feed Evaluation** (2-3 days) - Review recent posts for quality/relevance
4. **Decision** (within 1 week) - Accept, reject, or request changes
5. **Merge** (if accepted) - Added to list and OPML file

---

## Updating Existing Feeds

### Quality Decline

If you notice a feed has declined in quality:

1. Open an issue with evidence (recent posts, examples)
2. Suggest either:
   - Downgrading star rating
   - Moving to different category
   - Removing from list

### Broken Links

If an RSS feed URL changes:

1. Find the new URL
2. Submit PR with updated link
3. OR open an issue if you can't find it

### Frequency Changes

If a feed's update frequency changes significantly:

1. Submit PR updating the frequency notation
2. If it becomes inactive (6+ months), suggest removal

---

## Code of Conduct

### Our Standards

- Be respectful and constructive
- Focus on the quality of the feed, not personal attacks
- Provide evidence for claims
- Accept feedback gracefully

### Unacceptable Behavior

- Personal attacks or insults
- Self-promotion without genuine value
- Spam or promotional content
- Bad faith arguments

---

## Questions?

Open an issue labeled `question` or reach out:

- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your@email.com
- Twitter: [@yourhandle](https://twitter.com/yourhandle)

---

## Recognition

Contributors will be recognized in:

- GitHub's automatic contributor list
- Acknowledgment in release notes
- Special recognition for significant contributions (10+ valuable additions)

Thank you for helping make this resource better! 🚀
