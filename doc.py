from rapidfuzz import fuzz #used for fuzzy logic,calculate similarity score
from sentence_transformers import SentenceTransformer, util #provides ai modal, to calculate similarity
import PyPDF2 #used to read pdf file

# Read PDF
with open("Cloud.pdf", "rb") as f: #read pdf in binary mode
    text = "\n".join( #joins all pages into one text
        page.extract_text() or "" #extract text from each page
        for page in PyPDF2.PdfReader(f).pages #loop through all pages for read the data
    )

# remove spaces, split lines, remove empty values
lines = [ #clean lines lines list madhye store
    line.strip() #remove extra spaces
    for line in text.split("\n") #split text line by line
    if line.strip() #keep only non-empty lines
]

chunks = [] #store chunks
# create chunks of 6 lines each
for i in range(0, len(lines), 6): #move 6 lines at a time
    chunks.append(
        " ".join(lines[i:i + 6]) #join 6 lines into one chunk
    )

# semantic search
model = SentenceTransformer("all-MiniLM-L6-v2") #load embedding model

embeddings = model.encode(chunks,convert_to_tensor=True) #convert chunks into embeddings

print("\nEmbeddings Created Successfully")
print("\nEmbeddings Stored Successfully!")
print("Shape:", embeddings.shape) #show embedding shape

while True:
    q = input("\nAsk Question (exit to stop): ") #take user question
    if q.lower() == "exit": #stop program if user types exit
        break

    # compare question with all chunks using fuzzy logic
    best = max( #Max similarity chunk shodhto.
        chunks,
        key=lambda s: fuzz.token_sort_ratio( #Score deto.
            q.lower(), #convert question to lowercase
            s.lower() #convert chunk to lowercase
        )
    )

    score = fuzz.token_sort_ratio(
        q.lower(), #question
        best.lower() #best matching chunk
    ) #calculate similarity score

    print("\nFuzzy Score:", score) #show fuzzy score

    if score >= 75: #if score is high
        print("\n[Fuzzy Answer]")
        print(best) #print best fuzzy matched chunk

    else: #if fuzzy score is low
        q_emb = model.encode(q,convert_to_tensor=True) #convert question into embedding

        idx = util.cos_sim( #compare
            q_emb, #question embedding
            embeddings #all chunk embeddings

        )[0].argmax().item() #find most similar chunk index

        print("\n[Semantic Answer]")
        print(chunks[idx]) #print most similar chunk
                           #Tensor → normal integer.