import ollama

cat_facts = []
with open("cat-facts.txt", "r", encoding="utf-8") as f:
    cat_facts = f.readlines()
    print(f'Loaded {len(cat_facts)} rows of cat facts') 

EMBEDDING_MODEL = "bge-base-en-v1.5-local"
LANGUAGE_MODEL = "llama-3.2-1b-instruct-local"

VECTOR_DB = []

def load_chunks_to_vector_db(chunk):
    embedding = ollama.embeddings(model=EMBEDDING_MODEL, prompt=chunk)["embedding"]
    VECTOR_DB.append((embedding, chunk))

for i, chunk in enumerate(cat_facts):
    load_chunks_to_vector_db(chunk)
    print(f'Loaded chunk {i+1}/{len(cat_facts)} to vector DB')

def cosine_similarity(a, b):
  dot_product = sum([x * y for x, y in zip(a, b)])
  norm_a = sum([x ** 2 for x in a]) ** 0.5
  norm_b = sum([x ** 2 for x in b]) ** 0.5
  return dot_product / (norm_a * norm_b)

# find the most closed related chunks
def retrieve(query, top_n=3):
    query_embedding = ollama.embeddings(model=EMBEDDING_MODEL, prompt=query)["embedding"]
    similarities = []
    for embedding, chunk in VECTOR_DB:
        similarity = cosine_similarity(query_embedding, embedding)
        similarities.append((chunk, similarity))
    similarities.sort(key=lambda x: x[1], reverse=True)
    return similarities[:top_n]
    
# input
input_query = input("Ask me a question: ")
retrieved_knowledge = retrieve(input_query)

print("Retrieved knowledge:")
for chunk, similarity in retrieved_knowledge:
    print(f" - (similarity: {similarity: .2f}) {chunk} ")

print("input_query:", input_query)
instruction_prompt = f"""You are a helpful chatbot.
Use ONLY the following pieces of context to answer the question. Do NOT invent information.
Context:
{'\n'.join([f' - {chunk.replace(chr(10), ' ').strip()}' for chunk, _ in retrieved_knowledge])}

Question: {input_query}

Answer using the context. If the answer is not explicitly in the context, you may provide a reasonable answer only using the context, otherwise say "I don't know".""" 

print(instruction_prompt)

# chatbot
response = ollama.chat(
    model = LANGUAGE_MODEL,
    messages = [
        {"role": "user", "content": instruction_prompt}
    ],
    stream = True
)

print("Chatbot response:")

for chunk in response:
    print(chunk['message']['content'], end="", flush=True)

