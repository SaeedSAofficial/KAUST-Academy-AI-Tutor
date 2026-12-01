# Summer week 6: NLP I: text basics → embeddings → RNNs → seq2seq

Classical NLP up to encoder-decoder models. Several labs use Arabic data.

## Schedule and slides (newest official decks)

| Day | Topic | Decks |
|---|---|---|
| 1 | Introduction to NLP | [01 Introduction to NLP](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Natural_Language_Processing/01_Introduction_to_NLP.pdf) |
| 2 | Vector spaces and word embeddings | [02 Vector Space and Word Embeddings](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Natural_Language_Processing/02_Vector_Space_and_Word_Embeddings.pdf) |
| 3–4 | RNNs and their improvements (LSTM/GRU) | [03 Recurrent Neural Networks](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Natural_Language_Processing/03_Recurrent_Neural_Networks.pdf) |
| 5 | Sequence-to-sequence models | [04 Sequence to Sequence Models](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Natural_Language_Processing/04_Sequence_to_Sequence_Models.pdf) |

## Key ideas

- **Pre-processing**: tokenisation, normalisation (for Arabic: diacritics and alef/ya variants), stop words, stemming vs lemmatisation.
- **Features**: bag-of-words, n-grams, **TF-IDF** `tf · log(N/df)`.
- **Embeddings**: the distributional hypothesis. **word2vec** (skip-gram/CBOW with negative sampling), **GloVe** (global co-occurrence), fastText (subwords). Cosine similarity and analogies (king − man + woman ≈ queen).
- **RNN patterns**: many-to-one (sentiment), one-to-many (generation and captioning), many-to-many (tagging, translation). **BPTT** brings vanishing and exploding gradients. Fixes: gradient clipping, LSTM (cell state + gates), GRU (update and reset gates).
- **Seq2seq**: an encoder RNN compresses the source into a context vector, and a decoder RNN generates the target. Teacher forcing during training, greedy or beam search at inference.
  The single fixed-size context is a **bottleneck** for long sentences, which motivates attention (week 7).

## Labs

| Lab | Open |
|---|---|
| Text Pre Processing | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Text_Pre_Processing.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Text_Pre_Processing.ipynb) |
| N-gram features (exercise) | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Text_Feature_Engineering_%28N_Grams%29.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Text_Feature_Engineering_%28N_Grams%29.ipynb) |
| GloVe word embeddings | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/WordEmbedding%28GloVe%29.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/WordEmbedding%28GloVe%29.ipynb) |
| Vanilla RNN in NumPy | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Numpy_Vanilla_RNN.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Numpy_Vanilla_RNN.ipynb) |
| RNN Many to One | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/RNN_Many_to_One.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/RNN_Many_to_One.ipynb) |
| RNN One to Many | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/RNN_One_to_Many.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/RNN_One_to_Many.ipynb) |
| RNN vs LSTM vs GRU | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/RNN_LSTM_GRU.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/RNN_LSTM_GRU.ipynb) |
| Review sentiment (LSTM/GRU) | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/RNN_LSTM_GRU_Review_Sentiment_Analysis.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/RNN_LSTM_GRU_Review_Sentiment_Analysis.ipynb) |
| Arabic→English seq2seq | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Arabic-English_Seq2Seq_Translation.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Arabic-English_Seq2Seq_Translation.ipynb) |
| English Japanese Seq2Seq Translation | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/English_Japanese_Seq2Seq_Translation.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/English_Japanese_Seq2Seq_Translation.ipynb) |

## Homeworks (solutions next to each one in the official repo)

| Homework | Open |
|---|---|
| N-gram language models | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/NLP_Homeworks/N_Gram_Probabilistic_Language_Models_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/NLP_Homeworks/N_Gram_Probabilistic_Language_Models_Homework_Assignment.ipynb) |
| Text classification with NN | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/NLP_Homeworks/Text_Classification_with_NN_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/NLP_Homeworks/Text_Classification_with_NN_Homework_Assignment.ipynb) |

## Self-check

**1.** TF-IDF: why the log(N/df) factor?
<details><summary>Answer</summary>

It down-weights words that appear in many documents (like 'the'), which carry little discriminative information.
</details>

**2.** Which LSTM gate decides what to erase from the cell state?
<details><summary>Answer</summary>

The forget gate.
</details>

**3.** What is teacher forcing, and what is its downside?
<details><summary>Answer</summary>

Feeding the ground-truth previous token to the decoder during training. It speeds up learning but creates a train/test mismatch (exposure bias).
</details>

**4.** Why does vanilla seq2seq struggle with long sentences?
<details><summary>Answer</summary>

The whole source sentence has to squeeze into one fixed-size context vector.
</details>

**5.** What does gradient clipping fix?
<details><summary>Answer</summary>

Exploding gradients, by capping the gradient norm before the update.
</details>

Ask the tutor for more: `quiz me on summer week 6`.
