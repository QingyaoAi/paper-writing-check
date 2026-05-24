---
## Page 1

How to write research papers for
Computer Science?
Lecture 2 General Structure
Qingyao Ai

---
## Page 2

Outline
How to write a “well-written” paper?
}
} Language Style
} Content Structure
Section Content
}
} Abstract
} Introduction
} Related Work
} Methodology
} Experiment
} Conclusion and Future Work

---
## Page 3

Recall that …
Why we write research papers…
}
To accumulate knowledge.
}
To introduce scientific discovery or contribution to others.
}
} “For an idea to survive, other scientists must be persuaded of its relevance and
correctness”
…
}
Who we are writing for …
}
} To reviewers …
} To scientists …
} To general publics …

---
## Page 4

How to write a “well-written” paper?
Who is the judge?
}
} Me? No!
} The Reviewer!
} Put yourself in other’s shoes: think from the perspective of the reviewers.
What makes a paper “well-written”?
}
} Beautify vocabulary?
} Complex sentences?
} Nice pictures and tables?
} …
Easy to Read
} All those are useless if the paper is not !

---
## Page 5

Why a good paper needs to be Easy to Read?
Reading and Learning is difficult
}
Human has limited attention and energy.
}
In order to write a review, reviewers need to …
}
} Understand the main idea of the paper
} Understand the contribution and hypothesis of the idea.
} Understand the theoretical background and evidence for the idea.
} Understand the logic and rationale of the experiments.
} Understand the meaning of the results
} …
To much to understand and learn.
}
Note that most reviewers are reviewing as volunteers!
}
Therefore, it’s particularly annoying if the paper is not Easy to Read.
}

---
## Page 6

How to be Easy-to-Read?
Goal:
}
Spend as less as possible on reading while understanding as
much as possible on the paper’s idea and contribution.
How?
}
} Mind your language styles
} Mind your content structures

---
## Page 7

Language Style
How to write language that is easy to read?
}
Writing should be taut: delete superfluous words, simplify
}
sentence structure and establish a logical flow

---
## Page 8

Language Style
} How to write language that is easy to read?
} 1. Writing should be taut: delete superfluous words, simplify sentence structure and establish a logical flow
} 2. Rules:
} a. Have one idea per sentence or paragraph and one topic per section
} b. Have a simple, logical organization
} c. Use short words
} d. Use short sentences with simple structure
} e. Keep paragraphs short
} f. Avoid buzzwords and cliches
} g. Avoid excess, in length or style
} h. Omit any unnecessary material
} i. Be specific, not vague or abstract
} j. Only break one of these rules if there is a good reason to do so
} 3. Examples
} a. use examples whenever it adds clarification
} 4. Definition
} a. give definition only when it is important now
} b. explain how it will be used, why it is interesting or how it fits into the overall plan
} 5. Contrasts
} a. should between new and current, not new and fictitious or new and ancient

---
## Page 9

Content Structure
“For an idea to survive, other scientists must be persuaded
of its relevance and correctness – not with rhetoric, but in
the established framework of a scientific publication.”
} What is an “established framework of a scientific publication”?

---
## Page 10

Content Structure
Ranking is a core problem of information retrieval (IR). Many IR applications such as ad-hoc retrieval, summarization and
recommendations are ranking problems by nature [23]. Among all the ranking paradigms, learning to rank is the most
widely used technology in modern search systems. The idea of learning to rank is to represent each object with a
manually designed feature vector and learn a ranking function with machine learning techniques. In document retrieval,
for example, the ranking objects are query- document pairs and the vector representation of a query-document pair
usually consists of multiple document or query features such as BM25 scores, click through rates, query quality scores etc.
The ranking functions are typically learned globally on labeled query- document pairs from a separate training dataset [3,
6, 21, 23, 27].
Such a global ranking function, however, may not be optimal for document retrieval as it ignores the differences between
feature distributions for each query. Depending on the query characteristics and user intents, relevant documents for
different queries often have different distributions in feature space. Considering two features such as word matching and
freshness, relevant pages for a query like “friends season 1 online watch" often have high scores on word matching but
freshness is a lower priority; relevant documents for a query such as “political news", on the other hand, should have high
values of freshness but word matching scores are less important. No matter how we design the feature vectors, these
differences are inevitable and hard to solve with a global ranking function.
A better paradigm for learning to rank is to learn a ranking model that can take into account the query-specific feature
distributions. Ideally, ranking functions would be constructed for each query separately [5, 16], but this would lead to
unreasonable cost and low generalization ability because the number of possible queries is almost infinite and we do not
know the feature distribution of an unseen query in advance. As a compromise, a more practical method is to learn a local
model for each query on the fly and use it to refine the ranking results. For example, a well-studied framework is to
represent each query with the top retrieved documents, namely the local ranking context. Previous studies [22, 28, 29,
39] have shown that pseudo relevance models learned from the local ranking context can significantly improve the
performance of many text- based retrieval models.
Given previous observations [22, 26, 39], it seems intuitive to assume that the local context information from top ranked
documents would benefit the performance of learning-to-rank systems. Nonetheless, the utility of this information has not
been fully studied. One of the key challenges is how to develop a ranking model by using the feature representations of
top results effectively and efficiently. On the one hand, there is no trivial solution to extract patterns from a group of
feature vectors with hundreds of dimensions (which is common in modern search engines). Instead, most previous
studies focus on constructing models using the text of documents alone [22, 38] and ignore other ranking signals. Those
methods usually require an additional feature extraction (e.g. term extractions from top documents) and retrieval process
in order to generate the final ranked list. On the other hand, re-ranking retrieved documents without considering their
inherent structure could be risky. Global information from the initial retrieval, namely the ranking positions of top results,
is a strong indicator of document relevance and should be considered when we encode and fine-tune the ranked list for
each query.
To tackle these challenges, we propose a Deep Listwise Context Model (DLCM) that directly encodes the feature vectors of
top retrieved documents to learn a local context embedding and use it to improve the learning-to-rank systems.
Specifically, we sequentially feed the original features of the top ranked results from a global learning-to-rank model into
a recurrent neural network (RNN). The network state and the hidden outputs of the RNN are then used to re-rank the
results from the initial retrieval. There are several properties of our model that make it novel compared to previous
studies. First, to the best of our knowledge, our model is the first model that directly incorporates the local ranking
context from top results into a learning-to-rank framework. Second, our model uses the original feature representations
and ranked lists from an existing system, which means that it can be directly deployed with most learning-to-rank models
without additional term or feature extraction from the top retrieved documents. We adopt a re-ranking framework and
require no additional retrieval process on document corpus after the initial run. Last, we propose an attention-based
listwise loss for the training of our model. Models trained with our attention-based loss are more efficient and effective
than those trained with traditional listwise loss functions such as ListMLE [36].
https://jw57xmsufn.feishu.cn/file/boxcnHHcwNa07vsQvqRhRukiCGd

---
## Page 11

Content Structure
Ranking is a core problem of information retrieval (IR). Many IR applications such as ad-hoc retrieval, summarization and
recommendations are ranking problems by nature [23]. Among all the ranking paradigms, learning to rank is the most
widely used technology in modern search systems. The idea of learning to rank is to represent each object with a
manually designed feature vector and learn a ranking function with machine learning techniques. In document retrieval,
for example, the ranking objects are query- document pairs and the vector representation of a query-document pair
usually consists of multiple document or query features such as BM25 scores, click through rates, query quality scores etc.
The ranking functions are typically learned globally on labeled query- document pairs from a separate training dataset [3,
6, 21, 23, 27].
Such a global ranking function, however, may not be optimal for document retrieval as it ignores the differences between
feature distributions for each query. Depending on the query characteristics and user intents, relevant documents for
different queries often have different distributions in feature space. Considering two features such as word matching and
freshness, relevant pages for a query like “friends season 1 online watch" often have high scores on word matching but
freshness is a lower priority; relevant documents for a query such as “political news", on the other hand, should have high
values of freshness but word matching scores are less important. No matter how we design the feature vectors, these
differences are inevitable and hard to solve with a global ranking function.
A better paradigm for learning to rank is to learn a ranking model that can take into account the query-specific feature
distributions. Ideally, ranking functions would be constructed for each query separately [5, 16], but this would lead to
unreasonable cost and low generalization ability because the number of possible queries is almost infinite and we do not
know the feature distribution of an unseen query in advance. As a compromise, a more practical method is to learn a local
model for each query on the fly and use it to refine the ranking results. For example, a well-studied framework is to
represent each query with the top retrieved documents, namely the local ranking context. Previous studies [22, 28, 29,
39] have shown that pseudo relevance models learned from the local ranking context can significantly improve the
performance of many text- based retrieval models.
Given previous observations [22, 26, 39], it seems intuitive to assume that the local context information from top ranked
documents would benefit the performance of learning-to-rank systems. Nonetheless, the utility of this information has not
been fully studied. One of the key challenges is how to develop a ranking model by using the feature representations of
top results effectively and efficiently. On the one hand, there is no trivial solution to extract patterns from a group of
feature vectors with hundreds of dimensions (which is common in modern search engines). Instead, most previous
studies focus on constructing models using the text of documents alone [22, 38] and ignore other ranking signals. Those
methods usually require an additional feature extraction (e.g. term extractions from top documents) and retrieval process
in order to generate the final ranked list. On the other hand, re-ranking retrieved documents without considering their
inherent structure could be risky. Global information from the initial retrieval, namely the ranking positions of top results,
is a strong indicator of document relevance and should be considered when we encode and fine-tune the ranked list for
each query.
To tackle these challenges, we propose a Deep Listwise Context Model (DLCM) that directly encodes the feature vectors of
top retrieved documents to learn a local context embedding and use it to improve the learning-to-rank systems.
Specifically, we sequentially feed the original features of the top ranked results from a global learning-to-rank model into
a recurrent neural network (RNN). The network state and the hidden outputs of the RNN are then used to re-rank the
results from the initial retrieval. There are several properties of our model that make it novel compared to previous
studies. First, to the best of our knowledge, our model is the first model that directly incorporates the local ranking
context from top results into a learning-to-rank framework. Second, our model uses the original feature representations
and ranked lists from an existing system, which means that it can be directly deployed with most learning-to-rank models
without additional term or feature extraction from the top retrieved documents. We adopt a re-ranking framework and
require no additional retrieval process on document corpus after the initial run. Last, we propose an attention-based
listwise loss for the training of our model. Models trained with our attention-based loss are more efficient and effective
than those trained with traditional listwise loss functions such as ListMLE [36].
https://jw57xmsufn.feishu.cn/file/boxcnt5XKMa53E106ZLCoNgWQMg

---
## Page 12

Content Structure
} “ established framework of a scientific publication”?
} Structures that most people use to write paper
} Structures that help people understand the main content without reading too
much text.
} Structures that help people quickly identify where they can find things that they
are interested in.

---
## Page 13

Content Structure
Write a good story
}
} 1. What reader needs to learn
} 2. ALWAYS keep a good story in mind. Thinking about what you want to convey and
use good results as backup
} 3. A good framework should start from the problem, then the tool and then the
reason why this tool better suits the problem

---
## Page 14

Content Structure
Section structure
}
A. Every section should follow as least one kind of structure:
}
} 1. General / Detail
Or call summary / explain. The begin of the section states the general structure, usage, advantage
of the model, than follows by formally definition and detail description.
} 2. Parallel or Logistic Sequence
The start of the section describe the structure or definition of the model or problem, then
follows by several different/sub-problems
} 3. Structured by complexity
give a simple case first, then explains more complex cases

---
## Page 15

Content Structure
Section structure
}
B. Brief summary on start and end of each section is helpful, so as a link
}
sentence to next section.
C. Section headings should reflect the article’s logical structure
}
D. Paragraph usually starts with a topic sentence that gives the main idea of the
}
paragraph. When the topic moves too far away from the first sentence, the
writer usually begins a new paragraph.

---
## Page 16

Q&A
Read the book:
}
https://pingpong.chalmers.se/public/pp/public_courses/course08583/published/
1510227352918/resourceId/4156227/content/Zobel%20-
%20Writing%20for%20computer%20science%203rd%20edition.pdf
or the short version
https://yosnex.files.wordpress.com/2015/11/ref-3-writing-for-computer-
science.pdf

---
## Page 17

Auxiliary Materials
Section Content
}
} Abstract
} Introduction
} Related Work
} Methodology
} Experiment
} Conclusion and Future Work

---
## Page 18

Abstract
1. Paper should be complete even if the abstract is removed
}
2. Abstract should inform readers what the problem is, why it is
}
important and what we do.
3. More specific, we should first frame the question or field we work on,
}
introduce the motivation and the problem of existing work. Description
on actual work should be short.
4. The more specific an abstract is, the more interesting it is likely to be.
}
5. Abstracts should be self-contained and written for as broad an
}
audience as possible.

---
## Page 19

Introduction
1. background material
}
2. What is the problem your paper works on? Why is it important?
}
3. Introduction is an overview of the article’s intended structure
}
4. Save technicalities for later, so that readers who can’t understand the details
}
of paper can understand the results and importance of paper.
5. Start out by being fairly general and gradually narrow your focus.
}
6. Introduction could or should be an expansion of abstract
}
7.Each sentence should have strictly logistic relation, you must make
}
reviewer think there is no other way to formulate this problem
8.Use sentence from other paper is better, but should follow your logistic
}
structure.
9. introduction should clearly tell the reader what in the article is new and
}
what the outcomes are. You have to reveal the results but you doesn’t
need to reveal how they were achieved here.

---
## Page 20

Related Work
1. The work that our work has concerned or used
}

---
## Page 21

Hypothesis and Experiments
1. The more vulnerable a hypothesis is to falsification, the more convincing is a
}
successful demonstration.
2. There are four kinds of evidence that can be used to support a hypothesis:
}
} Analysis or proof: a formal proof
} Model: a mathematical description of the hypothesis
} Simulation: an implementation of the hypothesis
} Experiment: a full test of the hypothesis
3. When designing an experiment:
}
} a. An experiment should only succeed if the hypothesis is correct.
} b. When there are other possible interpretations of the results, designing further tests
to eliminate these possibilities.
} c. It is worth considering whether the results obtained are sensible.

---
## Page 22

Analysis
1. Compare with other’s work, what are the advantages and disadvantages.
}
2. Group experiment results, analyze results line by line, each paragraph has a
}
core
3. It is always good to give example in analysis, especially when describing why
}
something interesting happens
4. Analyze results as they are presented
}
5. Use description of baselines to justify your general arguments (such as the
}
properties of )

---
## Page 23

Conclusion and Future Work
1. start out by being specific to your problem and gradually broaden the topic
}
to general.

---
## Page 24

Figures
Tools:
}
} Matplotlib
} Latex
} OmniGraffle
} PowerPoint
} …
Advice
}
} Always think about what to convey in the figure first!
} Decide what to use according to why we need it.
} Start with template online
} E.g.,Matplotlib has a lot of template online
} Create your own template
} Write re-usable figure scripts (e.g.,following design paradigm in software engineering class)
} Next time,just replace the data points with new numbers.