# Utils for operations with lists
# TODO: Add more funcs and test for them


def chunk(item: list, amount: int) -> list[list]:
    """
    Splits a list into chunks.
    example: util.chunk([1, 2, 3, 4], 2)
    returns: [[1, 2], [3, 4]]

    Args:
        item (list): The list to chunk
        amount (int): Chunk the list into item

    Returns:
        list: a list containing the chunked list.
    """

    chunks = []
    for start in range(0, len(item), amount):
        end = start + amount
        chunks.append(item[start:end])
    return chunks


def slugify(text: str) -> str:
    """
    Takes a string and changes it to a lowercase hyhenated string
    example: utils.slugify("Hello, World!")
    returns: hello-world

    Args:
        text (str): The text to change

    Returns:
        str: The slugified string
    """

    slugified = text.strip().lower().replace(" ", "-")
    return slugified
