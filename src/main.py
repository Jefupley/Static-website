from textnode import TextNode, TextType

def main():
    link =  TextNode("test_run", TextType.BOLD, "https://boot.dev")
    print(link)

main()
