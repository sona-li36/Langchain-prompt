from langchain_core.prompts import PromptTemplate


#template
template = PromptTemplate(
   template ="""
Please summmarize the research papper titled "{paper_input}" with the following specifications:
Explnation Style: {style_input}
Explanation Lenghth: {lenghth_input}
1. Mathematical Details:
     - Include relevant mathematical equation if present in the page.add()
     -Explain the mathematical concept using simple,intuitive code snippet where appliacable.
2.Analogies
     -Use relatable is not available in the papper,respond with: "Insuff9icient information available" istead of guessing.
     Ensure the summary is clear,accurate, and aligned with the provided style and length. 
     """,
input_variables=['paper_input', 'style_input', 'lenghth_input'],
 validate_template=True
)

template.save('template.json')