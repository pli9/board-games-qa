import streamlit as st
import pypdf
import io
import sys
import warnings

# Suppress warnings
warnings.filterwarnings("ignore")

# Page configuration
st.set_page_config(
    page_title="Board Game Manual Q&A",
    page_icon="🎲",
    layout="wide"
)

# Initialize session state
if 'manual_text' not in st.session_state:
    st.session_state.manual_text = ""
if 'qa_pipeline' not in st.session_state:
    st.session_state.qa_pipeline = None

@st.cache_resource
def load_qa_model():
    """Load the question answering model and tokenizer"""
    try:
        # Import transformers here to avoid startup issues
        from transformers import pipeline, AutoTokenizer, AutoModelForQuestionAnswering
        import torch
        
        model_name = "distilbert/distilbert-base-cased-distilled-squad"
        st.info("🤖 Loading AI model... This may take a few moments on first run.")
        
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForQuestionAnswering.from_pretrained(model_name)
        qa_pipeline = pipeline(
            "question-answering",
            model=model,
            tokenizer=tokenizer,
            device=0 if torch.cuda.is_available() else -1
        )
        st.success("✅ AI model loaded successfully!")
        return qa_pipeline
    except Exception as e:
        st.error(f"❌ Error loading model: {str(e)}")
        st.info("💡 Try refreshing the page or check your internet connection.")
        return None

@st.cache_resource
def extract_text_from_pdf(pdf_file):
    """Extract text from uploaded PDF file"""
    try:
        pdf_reader = pypdf.PdfReader(io.BytesIO(pdf_file.read()))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        st.error(f"Error reading PDF: {str(e)}")
        return ""

def simple_text_search(question, context):
    """Simple fallback text search when AI model is not available"""
    question_words = question.lower().split()
    context_lower = context.lower()
    
    # Look for sentences containing question keywords
    sentences = context.split('.')
    best_sentences = []
    
    for sentence in sentences:
        sentence_lower = sentence.lower()
        match_count = sum(1 for word in question_words if word in sentence_lower)
        if match_count > 0:
            best_sentences.append((sentence.strip(), match_count))
    
    # Sort by relevance and return top matches
    best_sentences.sort(key=lambda x: x[1], reverse=True)
    
    if best_sentences:
        # Return the most relevant sentence
        return best_sentences[0][0], 0.5  # Fixed confidence score for simple search
    
    return "No relevant information found in the manual.", 0.0

def chunk_text(text, max_length=512, overlap=50):
    """Split text into chunks for better processing"""
    words = text.split()
    chunks = []
    
    for i in range(0, len(words), max_length - overlap):
        chunk = " ".join(words[i:i + max_length])
        chunks.append(chunk)
        
    return chunks

def answer_question(question, context, qa_pipeline):
    """Answer a question using the QA model or fallback to simple search"""
    try:
        if qa_pipeline is None:
            # Fallback to simple text search
            return simple_text_search(question, context)
            
        # If context is too long, split it into chunks
        chunks = chunk_text(context, max_length=400)
        
        best_answer = ""
        best_score = 0
        
        for chunk in chunks:
            if len(chunk.strip()) > 0:
                result = qa_pipeline(question=question, context=chunk)
                if result['score'] > best_score:
                    best_score = result['score']
                    best_answer = result['answer']
        
        return best_answer, best_score
    except Exception as e:
        st.error(f"Error with AI model, falling back to simple search: {str(e)}")
        return simple_text_search(question, context)

# Main app
def main():
    st.title("🎲 Board Game Manual Q&A Assistant")
    st.markdown("Upload a board game manual PDF and ask questions about the rules!")
    
    # Sidebar for file upload
    with st.sidebar:
        st.header("📄 Upload Manual")
        uploaded_file = st.file_uploader(
            "Choose a PDF file",
            type="pdf",
            help="Upload your board game manual in PDF format"
        )
        
        if uploaded_file is not None:
            with st.spinner("Extracting text from PDF..."):
                manual_text = extract_text_from_pdf(uploaded_file)
                st.session_state.manual_text = manual_text
            
            if manual_text:
                st.success(f"✅ PDF processed successfully!")
                st.info(f"Extracted {len(manual_text)} characters")
                
                # Show preview of extracted text
                with st.expander("Preview extracted text"):
                    st.text_area(
                        "Text preview:",
                        manual_text[:1000] + "..." if len(manual_text) > 1000 else manual_text,
                        height=200,
                        disabled=True
                    )
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("🤖 Ask Questions")
        
        if st.session_state.manual_text:
            # Load model
            if st.session_state.qa_pipeline is None:
                with st.spinner("Loading AI model for question answering..."):
                    st.session_state.qa_pipeline = load_qa_model()
            
            # Show model status
            if st.session_state.qa_pipeline is not None:
                st.success("🤖 AI Question Answering Model: Ready")
            else:
                st.warning("⚠️ AI model unavailable - using simple text search instead")
            
            question = st.text_input(
                "Enter your question about the board game:",
                placeholder="How many players can play this game?",
                key="question_input"
            )
            
            if st.button("Get Answer", type="primary"):
                if question.strip():
                    with st.spinner("Finding answer..."):
                        answer, confidence = answer_question(
                            question, 
                            st.session_state.manual_text,
                            st.session_state.qa_pipeline
                        )
                    
                    if answer:
                        st.subheader("📋 Answer:")
                        st.write(answer)
                        
                        # Show confidence score
                        confidence_color = "green" if confidence > 0.7 else "orange" if confidence > 0.4 else "red"
                        st.markdown(f"**Confidence:** :{confidence_color}[{confidence:.2%}]")
                        
                        if confidence < 0.4:
                            st.warning("⚠️ Low confidence answer. The model might not be certain about this information.")
                    else:
                        st.error("❌ Could not find an answer to your question.")
                else:
                    st.warning("Please enter a question.")
            
            # Example questions
            st.subheader("💡 Example Questions")
            example_questions = [
                "How many players can play this game?",
                "What is the age recommendation?",
                "How long does a typical game last?",
                "How do you win the game?",
                "What are the setup instructions?",
                "What happens when you roll a six?",
                "How do you move pieces on the board?"
            ]
            
            def update_value(value):
                st.session_state.question_input = value
            
            for i, example in enumerate(example_questions):
                st.button(f"🎯 {example}", key=f"example_{i}", on_click=update_value, args=(example,))
        else:
            st.info("👆 Please upload a PDF manual using the sidebar to get started.")
    
    with col2:
        st.header("ℹ️ How it works")
        st.markdown("""
        1. **Upload** your board game manual as a PDF
        2. **Wait** for text extraction to complete
        3. **Ask** questions about the rules
        4. **Get** AI-powered answers with confidence scores
        
        ### Model Information
        - **Model:** DistilBERT (Question Answering)
        - **Source:** HuggingFace Transformers
        - **Capability:** Extractive Q&A from text
        
        ### Tips for better results:
        - Ask specific questions
        - Use clear, simple language
        - Questions about rules work best
        - Check confidence scores
        """)
        
        if st.session_state.manual_text:
            st.subheader("📊 Document Stats")
            text_length = len(st.session_state.manual_text)
            word_count = len(st.session_state.manual_text.split())
            st.metric("Characters", f"{text_length:,}")
            st.metric("Words", f"{word_count:,}")
            st.metric("Estimated Pages", f"{word_count // 250}")

if __name__ == "__main__":
    main()
