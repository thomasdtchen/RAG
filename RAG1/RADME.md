## Guide 
https://v11enp9ok1h.feishu.cn/wiki/Q5ZSwH4SGi2MFbk1Wooc53E7n4A


### install 
#### ollama pull hf.co/CompendiumLabs/bge-base-en-v1.5-gguf
Manally download the gguf from https://huggingface.co/CompendiumLabs/bge-base-en-v1.5-gguf/blob/main/bge-base-en-v1.5-f32.gguf   
create a Modelfile   
run command: ollama create bge-base-en-v1.5-local -f Modelfile

#### ollama pull hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF
https://huggingface.co/bartowski/Llama-3.2-1B-Instruct-GGUF/blob/main/Llama-3.2-1B-Instruct-Q8_0.gguf
ollama create llama-3.2-1b-instruct-local -f Modelfile2


#### chatbot
tell me about cat speed 