"""
Generation by NGrams starter
"""
from lab_3_generate_by_ngrams.main import (
    GreedyTextGenerator,
    NGramLanguageModel,
    TextProcessor,
    WordProcessor,
)

# pylint:disable=too-many-locals, unused-import, unused-variable


def main() -> None:
    """
    Launches an implementation.

    In any case returns, None is returned
    """
    text = " "
    with open(
        "./lab_3_generate_by_ngrams/assets/Harry_Potter.txt", "r", encoding="utf-8"
    ) as text_file:
        text = text_file.read()
    result = None

    test_processor = TextProcessor('_')

    encoded = test_processor.encode("human-written")

    print(test_processor._tokenize("human-written"))
    print(encoded)
    print(test_processor._storage)

    encoded_text = test_processor.encode(text[:30])
    if  encoded_text is not None:
        decoded_text = test_processor.decode(encoded_text)
        print(f"Decoded text: {decoded_text}")

    processor = WordProcessor('</s>')

    encoded_text = processor.encode(text[:100])
    if encoded_text is not None:
        decoded_text = processor.decode(encoded_text)
    print(f"Decoded text: {decoded_text}")


    ngram_processor = TextProcessor('_')
    encoded_corpus = ngram_processor.encode(text)

    if encoded_corpus is not None:
        model = NGramLanguageModel(encoded_corpus, 7)

        if model.build():
            generator = GreedyTextGenerator(model, ngram_processor)
            result_text = generator.run('Vernon', 51)

            print("---Result generation (N=7, length=51) ---")
            print("'Vernon'")
            print(f"Generated text: {result_text}")
        else:
            print("Model building failed")
    else:
        print("Error")

    assert result_text
if __name__ == "__main__":
    main()
