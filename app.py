from flask import Flask, jsonify
from neo4j import GraphDatabase
import os

app = Flask(__name__)

URI = os.getenv("NEO4J_URI")
USER = os.getenv("NEO4J_USER")
PASSWORD = os.getenv("NEO4J_PASSWORD")

driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))

@app.route("/")
def home():
    return "Render + AuraDB Demo ажиллаж байна!"

@app.route("/add")
def add_node():
    with driver.session() as session:
        result = session.run("CREATE (n:Demo {name:'Render'}) RETURN n.name AS name")
        name = result.single()["name"]
        return f"Node '{name}' AuraDB дээр үүслээ!"

@app.route("/list")
def list_nodes():
    with driver.session() as session:
        result = session.run("MATCH (n:Demo) RETURN n.name AS name")
        names = [record["name"] for record in result]
        return jsonify(names)

if __name__ == "__main__":
    app.run()
