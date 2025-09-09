import streamlit as st

def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence based on given parameters.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: The arithmetic sequence as a list of numbers
    """
    sequence = []
    for i in range(num_terms):
        term = first_term + (i * common_difference)
        sequence.append(term)
    return sequence

def main():
    # Set page configuration
    st.set_page_config(
        page_title="Arithmetic Sequence Generator",
        page_icon="🔢",
        layout="centered"
    )
    
    # Main title and description
    st.title("🔢 Arithmetic Sequence Generator")
    st.markdown("""
    Generate arithmetic sequences by specifying the first term, common difference, and number of terms.
    
    **Formula:** aₙ = a₁ + (n-1)d
    - a₁ = first term
    - d = common difference
    - n = term position
    """)
    
    # Create input section
    st.header("Input Parameters")
    
    # Input fields with columns for better layout
    col1, col2, col3 = st.columns(3)
    
    with col1:
        first_term = st.number_input(
            "First Term (a₁)",
            value=1.0,
            help="The first number in the sequence"
        )
    
    with col2:
        common_difference = st.number_input(
            "Common Difference (d)",
            value=1.0,
            help="The constant difference between consecutive terms"
        )
    
    with col3:
        num_terms = st.number_input(
            "Number of Terms",
            min_value=1,
            max_value=1000,
            value=10,
            step=1,
            help="How many terms to generate (max 1000)"
        )
    
    # Validation and generation
    if st.button("Generate Sequence", type="primary"):
        try:
            # Convert num_terms to integer for validation
            num_terms_int = int(num_terms)
            
            # Validate inputs
            if num_terms_int <= 0:
                st.error("Number of terms must be a positive integer.")
                return
            
            if num_terms_int > 1000:
                st.error("Number of terms cannot exceed 1000 for performance reasons.")
                return
            
            # Generate the sequence
            sequence = generate_arithmetic_sequence(first_term, common_difference, num_terms_int)
            
            # Display results
            st.header("Generated Arithmetic Sequence")
            
            # Show sequence information
            st.info(f"**Sequence Info:** First term = {first_term}, Common difference = {common_difference}, Terms = {num_terms_int}")
            
            # Display the sequence in a nice format
            if len(sequence) <= 50:
                # For shorter sequences, display as a formatted list
                sequence_str = ", ".join([str(term) for term in sequence])
                st.success(f"**Sequence:** {sequence_str}")
            else:
                # For longer sequences, display in a more compact format
                st.success("**Sequence generated successfully!**")
                
                # Show first and last few terms
                first_few = sequence[:5]
                last_few = sequence[-5:]
                
                st.write("**First 5 terms:**", ", ".join([str(term) for term in first_few]))
                st.write("**Last 5 terms:**", ", ".join([str(term) for term in last_few]))
            
            # Display as expandable section for all terms
            with st.expander("View All Terms"):
                # Create columns for better display
                terms_per_row = 10
                for i in range(0, len(sequence), terms_per_row):
                    row_terms = sequence[i:i+terms_per_row]
                    row_str = ", ".join([f"{term:g}" for term in row_terms])
                    st.text(f"Terms {i+1}-{min(i+terms_per_row, len(sequence))}: {row_str}")
            
            # Show some statistics
            st.subheader("Sequence Statistics")
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("First Term", f"{sequence[0]:g}")
            with col2:
                st.metric("Last Term", f"{sequence[-1]:g}")
            with col3:
                st.metric("Sum", f"{sum(sequence):g}")
            with col4:
                st.metric("Range", f"{sequence[-1] - sequence[0]:g}")
                
        except ValueError as e:
            st.error(f"Invalid input: {str(e)}")
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
    
    # Add some educational content
    st.markdown("---")
    st.subheader("About Arithmetic Sequences")
    
    with st.expander("Learn More"):
        st.markdown("""
        **What is an Arithmetic Sequence?**
        
        An arithmetic sequence is a sequence of numbers where each term after the first is obtained by adding a constant value (called the common difference) to the previous term.
        
        **Examples:**
        - 2, 4, 6, 8, 10... (first term = 2, common difference = 2)
        - 10, 7, 4, 1, -2... (first term = 10, common difference = -3)
        - 5, 5, 5, 5, 5... (first term = 5, common difference = 0)
        
        **Formula:**
        - nth term: aₙ = a₁ + (n-1)d
        - Sum of n terms: Sₙ = n/2 × [2a₁ + (n-1)d]
        """)

if __name__ == "__main__":
    main()
