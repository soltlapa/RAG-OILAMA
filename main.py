from rag import split_into_chunks, embed_chunk, save_embeddings, retrieve, rerank, generate

# 1. 文档分块
chunks = split_into_chunks("doc.md")
print(f"文档分块完成，共 {len(chunks)} 个块")

# 2. 向量化
embeddings = [embed_chunk(chunk) for chunk in chunks]
print(f"向量化完成，共 {len(embeddings)} 个向量")

# 3. 存入向量数据库
save_embeddings(chunks, embeddings)
print("存入向量数据库完成")

# 4. 交互式问答
print("输入问题开始对话，输入 q 退出\n")

while True:
    query = input("问题：").strip()
    if query.lower() == 'q':
        print("再见！")
        break
    if not query:
        continue
    
    # 检索
    query_embedding = embed_chunk(query)
    retrieved_chunks = retrieve(query_embedding, 5)
    
    # 重排序
    reranked_chunks = rerank(query, retrieved_chunks, 3)
    
    # 生成回答
    answer = generate(query, reranked_chunks)
    print(f"\n回答：{answer}\n")