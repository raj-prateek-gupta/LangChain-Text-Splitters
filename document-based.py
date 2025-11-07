from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

text = """
 
    class Car:

      def __init__(self, brand, model):
          self.brand = brand   # instance variable
          self.model = model   # instance variable

      
      def display_info(self):
          print(f"This car is a {self.brand} {self.model}.")

    # Create objects (instances) of the class
    car1 = Car("Toyota", "Corolla")
    car2 = Car("Tesla", "Model 3")

    car1.display_info()
    car2.display_info()

"""

python_splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON, chunk_size=175, chunk_overlap=0
)

result = python_splitter.split_text(text)

print(result)
print(len(result))