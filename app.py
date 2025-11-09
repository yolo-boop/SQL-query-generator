import streamlit as st
import google.generativeai as genai
GOOGLE_API_KEY="AIzaSyCJC-zsbH3kddXay31abhfkWLbe-Ee3wAk"
genai.configure(api_key=GOOGLE_API_KEY)
model=genai.GenerativeModel('gemini-flash-latest')
 


def main():
    st.set_page_config(page_title="SQL query generator", page_icon=":robot:")
    st.markdown(
        """
        <div style="text-align: center;">
             <h1>SQL query generator</h1>
             <h3>can generate SQL queries for you!</h3>
             <h4>with explanation as well!</h4>
             <p>This tool is a simple tool that allows you to generate SQL queries based on your prompts. </p>

        </div>

        """, unsafe_allow_html=True,
    )
    text_input= st.text_area("Enter your query here in plain inglis:")
    
    submit= st.button("Generate Sql Query")
    if submit:
        with st.spinner("Generating SQL query..."):
            template="""
            create a SQL Query snippet using the below text
            ```
            {text_input}

            ```
            I just want a SQL query. 
            """
            formatted_template= template.format(text_input= text_input)
            response=model.generate_content(formatted_template)
            sql_query= response.text
            sql_query= sql_query.strip().lstrip("```sql").rstrip("```")

            expected_output="""
            What would be the expected response of this SQL Query snippet:
            ```
            {sql_query}
            ```
            provide sample tabular Response with no explanation

            """
            expected_output_formatted= expected_output.format(sql_query= sql_query)
            eoutput= model.generate_content(expected_output_formatted)
            eoutput= eoutput.text

            explanation="""
            explain this Sql query
            ```
            {sql_query}
            ```
            provide with simplest of explanation

            """
            explanation_formatted= explanation.format(sql_query= sql_query)
            explanation= model.generate_content(explanation_formatted)
            explanation= explanation.text

            with st.container():
                st.success("Sql Query generated successfully: here is your query below:")
                st.code(sql_query, language="sql")

                st.success("Expected output of this SQL query will be:")
                st.markdown(eoutput)

                st.success("explanation of this SQL query will be:")
                st.markdown(explanation)


main()