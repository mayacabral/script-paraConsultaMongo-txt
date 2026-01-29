from pymongo import MongoClient
import re
import csv
import datetime

mongo_tribunal = 'XXX'
mongo_tribunal_db = mongo_tribunal["exemplo_database"]
mongo_tribunal_tokens = mongo_tribunal_db["exemplo_database"]


tokens = list(
    mongo_tribunal_tokens.find({
        "status": "ativo",
        "tipo": {"$in": ["a1", "a1x"]},
        "dataVerificacao": {
            "$lt": datetime.datetime(2026, 1, 27, 0, 0, 0, 666000)
        }
    })
)

with open("output.txt", "w", encoding="utf-8") as file:
    file.write("_id | oab | dominio | tribunal\n")
    file.write("-" * 40 + "\n")

    for item in tokens:
        _id = str(item.get("_id", ""))
        oab = item.get("oab", "")
        dominio = item.get("dominio", "")
        tribunal = item.get("tribunal", "")

        file.write(f"{_id} | {oab} | {dominio} | {tribunal}\n")

print("Arquivo output.txt gerado com sucesso ✅")