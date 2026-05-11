from dotenv import load_dotenv
import os

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException

load_dotenv()

prompt ='''
From the beloq article, extract movie name, budget, revenue, studio name in JSON output format
containing the following keys: 'movie_title', 'budget', 'revenue', 'studio'
 
Only return the valid JSON . No preamble
Artilce
======
{article}
'''
pt = PromptTemplate.from_template(prompt)
 
article_text='''
The highly anticipated sci-fi blockbuster “Galactic Dawn” launched worldwide this summer.
Produced by Nebula Studios, the film was created on an impressive $180 million budget.
Despite mixed early reviews, “Galactic Dawn” became a massive financial success,
earning a staggering $620 million in global box-office revenue.
Industry analysts say the film’s strong international appeal
and innovative visual effects contributed heavily to its commercial victory.
'''
 
 
llm=ChatGroq(model="llama-3.3-70b-versatile",
             api_key=os.getenv("GROQ_API_KEY"))
chain =pt|llm
 
response= chain.invoke({'article':article_text})
 
print(response.content)
 
