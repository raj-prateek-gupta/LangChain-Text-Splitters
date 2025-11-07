from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(file_path='GoogleNet.pdf')

docs = loader.load()

text_splitter = CharacterTextSplitter(
    separator="\n",
    chunk_size=1000,
    chunk_overlap=200,
    length_function= lambda x:len(x.split()),
    is_separator_regex=False,
)

texts = text_splitter.split_documents(docs)

print(len(docs))

print(len(texts))
print(texts[0].page_content)