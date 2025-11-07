from langchain_text_splitters import RecursiveCharacterTextSplitter
with open('text.txt') as f:
  text = f.read()

splitters = RecursiveCharacterTextSplitter(
  chunk_size= 100,
  chunk_overlap = 0
)

chunk_text = splitters.split_text(text)

print(chunk_text)
print(len(chunk_text))