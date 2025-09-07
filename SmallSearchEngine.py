documents = {
    1:"Python is a Popular Programming Language",
    2:"Search engine help find information on the internet",
    3:"Machine Learning and AI are the Part of Data Science",
    4:"Python is Widely used in AI & Data Science"
}

def search_engine(query,docs):
    query = query.lower()
    results = []
    for doc_id, content in docs.items():
        if query in content.lower():
            results.append((doc_id,content))
    return results
    
#Run The Search engine
while True:
    query = input("Search ")
    if query.lower() == "exit":
        break
    results = search_engine(query, documents)
    if results:
        print("\nResults")
        for doc_id, content in results:
            print(f"[Doc{doc_id}]{content}")
    else:
        print("No Result Found")
