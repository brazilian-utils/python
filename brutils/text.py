import re
import unicodedata

from brutils.data.enums import UF

LOWER_CASE_WORDS = (
    "a ao aos à às ante após até com da das de do dos del della den der di du "
    "e em na nas no nos num numa o para pela pelas pelo pelos perante por sem "
    "sob sobre van von"
).split()
COMPANY_DESIGNATIONS = (
    "CIA EIRELI EPP LTDA ME MEI S.A S.A. S.S. S/A S/S SCP"
).split()
DOCUMENT_ABBREVIATIONS = "CEP CNPJ CPF RG UF".split()
# "I", "V", "X" and "VI" are left out: they are also initials or words.
ROMAN_NUMERALS = (
    "II III IV VII VIII IX XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII "
    "XXIII XXIV XXV XXVI XXVII XXVIII XXIX XXX XXXI XXXII XXXIII XXXIV XXXV "
    "XXXVI XXXVII XXXVIII XXXIX"
).split()
UPPER_CASE_WORDS = (
    COMPANY_DESIGNATIONS + DOCUMENT_ABBREVIATIONS + ROMAN_NUMERALS
)

APOSTROPHES = "'’‘"
PUNCTUATION = '-/(){}[]"“”:;,' + APOSTROPHES
SEPARATOR_REGEX = re.compile(rf"(\s+|[{re.escape(PUNCTUATION)}])")
UF_SEPARATORS = (" - ", " – ", ", ", "/")


def capitalize(
    text: str,
    lower_case_words: list[str] | None = None,
    upper_case_words: list[str] | None = None,
) -> str:
    """
    Capitalizes a string the way a Brazilian name, company name or address is
    written.

    Args:
        text (str): The text.
        lower_case_words (list[str], optional): The words kept in lower case,
            instead of the default prepositions.
        upper_case_words (list[str], optional): The words kept in upper case,
            instead of the default acronyms.

    Returns:
        str: The capitalized text, "" if the value is not a string.

    Example:
        >>> capitalize("MARIA DA SILVA E SOUZA LTDA")
        'Maria da Silva e Souza LTDA'
        >>> capitalize("santa bárbara d'oeste/sp")
        "Santa Bárbara d'Oeste/SP"
    """
    if not isinstance(text, str):
        return ""

    lower_words = _to_set(lower_case_words, LOWER_CASE_WORDS, str.lower)
    upper_words = _to_set(upper_case_words, UPPER_CASE_WORDS, str.upper)
    tokens = [token for token in SEPARATOR_REGEX.split(text.strip()) if token]
    output: list[str] = []
    is_first_word = True

    for index, token in enumerate(tokens):
        if token.isspace():
            output.append(" ")
            continue

        if token in PUNCTUATION:
            output.append(token)
            continue

        lower, upper = token.lower(), token.upper()
        joined, next_word = _look_ahead(tokens, index)
        # "S/A" is split in three tokens.
        compound = "".join(output[-2:]).upper() + upper

        if compound != upper and compound in upper_words:
            output[-2:] = [compound]
        elif _is_particle(tokens, index):
            output.append(lower)
        elif not is_first_word and joined and lower in lower_words:
            output.append(lower)
        elif upper in upper_words and (
            upper != "ME"
            or _is_company_me(output, joined, next_word, upper_words)
        ):
            output.append(upper)
        elif upper in UF.names and _is_uf_position(output, next_word):
            output.append(upper)
        else:
            output.append(_capitalize_word(token))

        is_first_word = False

    return "".join(output)


def remove_accents(text: str) -> str:
    """
    Removes diacritical marks (accents, tildes, cedillas) from a string.

    Args:
        text (str): The text.

    Returns:
        str: The text without accents, "" if the value is not a string.

    Example:
        >>> remove_accents("São João del-Rei")
        'Sao Joao del-Rei'
    """
    if not isinstance(text, str):
        return ""

    return "".join(
        char
        for char in unicodedata.normalize("NFD", text)
        if not unicodedata.category(char).startswith("M")
    )


def _to_set(words: object, default: list[str], fold) -> set[str]:
    """
    Fold the case of a list of words.

    Args:
        words (object): The words given by the user.
        default (list[str]): The words used if none is given.
        fold (callable): str.lower or str.upper.

    Returns:
        set[str]: The words, without the values that are not strings.
    """
    if not isinstance(words, (list, tuple, set, frozenset)):
        words = default

    return {fold(word) for word in words if isinstance(word, str)}


def _is_word(token: str) -> bool:
    return not token.isspace() and token not in PUNCTUATION


def _look_ahead(tokens: list[str], index: int) -> tuple[bool, str]:
    """
    Find the word that follows a token.

    Args:
        tokens (list[str]): The tokens of the text.
        index (int): The position of the token.

    Returns:
        tuple[bool, str]: Whether only spaces, hyphens, slashes and
            apostrophes come before the next word, and the next word ("" at
            the end), which includes both sides of a slash ("S/A").
    """
    position = index + 1

    while position < len(tokens) and not _is_word(tokens[position]):
        position += 1

    if position == len(tokens):
        return False, ""

    joined = all(
        token.isspace() or token in f"-/{APOSTROPHES}"
        for token in tokens[index + 1 : position]
    )
    word = tokens[position]

    if tokens[position + 1 : position + 2] == ["/"]:
        word += "".join(tokens[position + 1 : position + 3])

    return joined, word


def _is_particle(tokens: list[str], index: int) -> bool:
    """
    Tell whether a token is the "d" of "d'Oeste" or the "s" of "Bob's".

    Args:
        tokens (list[str]): The tokens of the text.
        index (int): The position of the token.

    Returns:
        bool: True if the token stays in lower case.
    """
    is_possessive = (
        len(tokens[index]) == 1
        and index > 0
        and tokens[index - 1] in APOSTROPHES
    )
    is_elided = (
        tokens[index].lower() == "d"
        and index + 2 < len(tokens)
        and tokens[index + 1] in APOSTROPHES
        and _is_word(tokens[index + 2])
    )

    return is_possessive or is_elided


def _is_company_me(
    output: list[str], joined: bool, next_word: str, upper_words: set[str]
) -> bool:
    """
    Tell whether "me" is the company size (Microempresa), not the pronoun.

    Args:
        output (list[str]): The text already capitalized.
        joined (bool): Whether no punctuation comes before the next word.
        next_word (str): The next word, "" if there is none.
        upper_words (set[str]): The words written in upper case.

    Returns:
        bool: True at the end of the text or before another designation,
            unless it is attached to a word that is not one ("diga-me").
    """
    if (
        output
        and output[-1] in f"-{APOSTROPHES}"
        and "".join(output[-2:-1]).upper() not in COMPANY_DESIGNATIONS
    ):
        return False

    designation = next_word.upper()

    return not next_word or (
        joined
        and designation in COMPANY_DESIGNATIONS
        and designation in upper_words
    )


def _is_uf_position(output: list[str], next_word: str) -> bool:
    """
    Tell whether a state code is expected at this point of the text.

    Args:
        output (list[str]): The text already capitalized.
        next_word (str): The next word, "" if there is none.

    Returns:
        bool: True after a slash, or at the end after a separator.
    """
    if output[-1:] == ["/"]:
        return True

    return not next_word and "".join(output).endswith(UF_SEPARATORS)


def _capitalize_word(word: str) -> str:
    first = word[0].upper()

    # "ß" would become "SS".
    return (first if len(first) == 1 else word[0]) + word[1:].lower()
