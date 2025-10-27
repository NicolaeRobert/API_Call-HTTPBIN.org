"""
    In this project I am gonna offer the user 4 types of methods that he/she can call. The user must choose one and that method
    will be called for him, giving the respose that is being returned back from the server. 
    For this I am gonna use the httpbin.org to test all of the 4 methods(GET, POST, PUT, DELETE).
"""
import requests

# In this function we show the user the 4 types of methods that can be called and ask the user to choose one
def get_info():
    methods=["GET","POST","PUT","DELETE"]
    print("Thank you for choosing our app. You can call the next 4 methods.")
    print("Please choose one from the following(introduce the name of the one that you want to call):")

    for method in methods:
        print(method)

    method_name=input()
    if method_name.upper() in methods:
        return method_name.lower()
    
    print("Please rerun the app and introduce the name of the method as above.")
    return None

# In this function we call the method that the user has chosen. We also check if the respose code is good, case in whick we print the json response
def call_httpbin(method):
    url="https://httpbin.org/"+method
    response=requests.request(method,url)
    if response.status_code==200:
        print("\nEverything went great. Here is the json response:")
        print(response.json())
    else:
        print("Something went wrong. Please rerun the app and choose the method again.")

# The main function that calls the others in the right order and offers the good flow of the app
def main():
    method_name=get_info()
    if method_name!=None:
        call_httpbin(method_name)

# Call for the main function
if __name__=="__main__":
    main()