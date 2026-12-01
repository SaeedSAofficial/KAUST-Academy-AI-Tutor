# Summer week 7: NLP II: attention, transformers, LLMs, fine-tuning, prompting and RAG

The modern LLM stack.

## Schedule and slides (newest official decks)

| Day | Topic | Decks |
|---|---|---|
| 6 | Attention | [05 Attention Mechanism](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Natural_Language_Processing/05_Attention_Mechanism.pdf) |
| 7–8 | Transformers | [06 Transformers](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Natural_Language_Processing/06_Transformers.pdf) |
| 9 | Large language models | [07 Large Language Models](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Natural_Language_Processing/07_Large_Language_Models.pdf) |
| 9b | Fine-tuning LLMs and RLHF (PEFT, LoRA, DPO…) | [08 Fine Tuning LLMs and RLHF](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Natural_Language_Processing/08_Fine_Tuning_LLMs_and_RLHF.pdf) |
| 10 | Prompting and RAG | [09 Prompting and RAG](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Natural_Language_Processing/09_Prompting_and_RAG.pdf) |

## Key ideas

- **Attention** (Bahdanau/Luong): the decoder attends over all encoder states at each step, which removes the bottleneck. Self-attention = `softmax(QKᵀ/√d)V`.
- **Transformer**: encoder (bidirectional) and decoder (causal mask + cross-attention), multi-head attention, positional encodings (sinusoidal → learned → RoPE), residual connections + LayerNorm, FFN. Attention costs O(n²) in sequence length.
- **Model families**: encoder-only **BERT** (masked LM, good for classification and extraction), decoder-only **GPT/Llama** (next-token prediction, generation), encoder-decoder **T5/BART/mBART** (seq2seq tasks).
- **LLMs**: tokenisation (BPE/SentencePiece), scaling laws, pretraining → SFT/instruction tuning → alignment (RLHF/DPO). Decoding: greedy, beam, temperature, top-k, top-p.
- **PEFT**: **LoRA** learns a low-rank update `ΔW = BA` (rank r ≪ d) with the base weights frozen. **QLoRA** = 4-bit quantised base + LoRA.
- **Prompting**: zero/few-shot, chain-of-thought, role and format instructions.
- **RAG**: chunk → embed → vector index → retrieve top-k → put into the prompt → generate. Improvements: hybrid BM25 + dense retrieval, re-ranking, query rewriting, agentic multi-step retrieval. Evaluate retrieval and answer faithfulness separately.

## Labs

| Lab | Open |
|---|---|
| Attention (Arabic→English) | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Attention_Mechanism_Arabic_English.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Attention_Mechanism_Arabic_English.ipynb) |
| Self-attention & multi-head attention | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Self_Attention_%26_MHA.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Self_Attention_%26_MHA.ipynb) |
| attention-based-classifier | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/attention-based-classifier.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/attention-based-classifier.ipynb) |
| Encoder vs decoder vs enc-dec | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/EncoderVsDecoderVsEnc-Dec.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/EncoderVsDecoderVsEnc-Dec.ipynb) |
| BERT (Arabic) | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Transformers_with_BERT_Arabic.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Transformers_with_BERT_Arabic.ipynb) |
| Transformer finetuning | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Transformer_finetuning.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Transformer_finetuning.ipynb) |
| BERT & T5 QA | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/BERT_and_T5_for_Question_Answering_Solution.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/BERT_and_T5_for_Question_Answering_Solution.ipynb) |
| mBART Fine-tuning | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/mBART_Fine-tuning.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/mBART_Fine-tuning.ipynb) |
| Pretraining a Language Model From Scratch | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Pretraining_a_Language_Model_From_Scratch.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Pretraining_a_Language_Model_From_Scratch.ipynb) |
| Llama 3.2 conversational QA | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Llama3_2_1B_and_3B_Conversational_Question.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Llama3_2_1B_and_3B_Conversational_Question.ipynb) |
| SFT | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/SFT.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/SFT.ipynb) |
| PEFT: adapters & LoRA | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/PEFT_Adapters_and_LoRA.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/PEFT_Adapters_and_LoRA.ipynb) |
| QLoRA | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/QLoRA.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/QLoRA.ipynb) |
| Prompt Engineering | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Prompt_Engineering.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Prompt_Engineering.ipynb) |
| Prompting with local Ollama | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Prompt_Engineering_Ollama_local.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Prompt_Engineering_Ollama_local.ipynb) |
| Advanced & agentic RAG | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Advanced_RAG_and_Agentic_RAG.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Advanced_RAG_and_Agentic_RAG.ipynb) |
| Semantic search (refinery manual) | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Semantic_Search_in_a_Refinery_Manual.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Natural_Language_Processing/Semantic_Search_in_a_Refinery_Manual.ipynb) |

## Homeworks (solutions next to each one in the official repo)

| Homework | Open |
|---|---|
| Transformer from scratch (summarisation) | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/NLP_Homeworks/Transformer_from_Scratch_for_Text_Summarization_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/NLP_Homeworks/Transformer_from_Scratch_for_Text_Summarization_Homework_Assignment.ipynb) |
| BART fine-tuning | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/NLP_Homeworks/BART_Fine_tuning_for_Text_Summarization_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/NLP_Homeworks/BART_Fine_tuning_for_Text_Summarization_Homework_Assignment.ipynb) |
| RAG system baseline | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/NLP_Homeworks/RAG_System_Implementation_Baseline_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/NLP_Homeworks/RAG_System_Implementation_Baseline_Homework_Assignment.ipynb) |

## Self-check

**1.** Why does a decoder need a causal mask?
<details><summary>Answer</summary>

So position t cannot attend to future tokens. Otherwise training would leak the answer that next-token prediction is supposed to predict.
</details>

**2.** BERT vs GPT pretraining objective?
<details><summary>Answer</summary>

BERT: masked language modelling (bidirectional context). GPT: next-token (causal) language modelling.
</details>

**3.** LoRA with rank 8 on a 4096×4096 weight: how many trainable parameters vs full fine-tuning?
<details><summary>Answer</summary>

2·4096·8 = **65,536** vs 16,777,216, about 0.4%.
</details>

**4.** Name the core RAG steps.
<details><summary>Answer</summary>

Chunk documents → embed → index → embed the query and retrieve the top-k → add them to the prompt → generate (ideally with citations).
</details>

**5.** What does top-p (nucleus) sampling do?
<details><summary>Answer</summary>

It samples from the smallest set of tokens whose cumulative probability is at least p, so the candidate set adapts to the model's confidence.
</details>

Ask the tutor for more: `quiz me on summer week 7`.
