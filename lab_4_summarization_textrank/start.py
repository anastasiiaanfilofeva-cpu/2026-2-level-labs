"""
TextRank summarizer starter
"""

# pylint:disable=unused-variable, unused-import, duplicate-code

from lab_4_summarization_textrank.main import (
    SentencePreprocessor,
    SentenceEncoder,
    TextGraph,
    calculate_similarity,
)

def main() -> None:
    """
    Launches an implementation.

    In any case returns, None is returned
    """
    with open(
        "lab_4_summarization_textrank/assets/article_701.txt", "r", encoding="utf-8"
    ) as text_file:
        text = text_file.read()
    with open(
        "lab_4_summarization_textrank/assets/stop_words.txt", "r", encoding="utf-8"
    ) as text_file:
        stop_words = tuple(text_file.read().split("\n"))

    punctuation = (
        ".", ",", "!", "?"
    )
    sentence_preprocessor = SentencePreprocessor(
        stop_words,
        punctuation
    )
    sentence = sentence_preprocessor.get_sentences(text)

    sentence_encoder = SentenceEncoder()
    sentence_encoder.encode_sentences(sentence)

    if len(sentence) >2:
        similarity = calculate_similarity(
            sentence[0].get_encoded(),
            sentence[1].get_encoded()
        )
        print("Similarity:", similarity)

    graph = TextGraph()
    graph.build(sentence)

    print(sentence_preprocessor)
    print(sentence_encoder)
    print(graph)

    print("Number of sentences:", len(sentence))
    print("Number of vertices:", len(graph))

    result = graph.get_vertices()

    assert result


if __name__ == "__main__":
    main()
