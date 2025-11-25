"""Wikipedia API & Python Library"""

import wikipedia


def main():
    title = input("Enter page title: ")
    while title != "":
        try:
            wiki_page = wikipedia.page(title, auto_suggest=False)
            print(wiki_page.title)
            print(wiki_page.content)
            print(wiki_page.url)
        except wikipedia.PageError:
            print(f"Page id \"{title}\" does not match any pages. Try another id!\n")
        except wikipedia.DisambiguationError as error:
            print(f"We need a more specific title. Try one of the following, or a new search:")
            print(error.options)
        title = input("Enter page title: ")
    print("Thank you.")


main()