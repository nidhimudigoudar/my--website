import re
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

user_data = {
    "balance": 5215.89,
    "transactions": [
        {"date": "2025-08-19", "desc": "Starbucks", "amount": -5.50},
        {"date": "2025-08-18", "desc": "Salary Deposit", "amount": 3000.00}
    ]
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message", "").lower()

    if "balance" in user_input:
        response = f"Your current balance is ${user_data['balance']:.2f}."

    elif "transaction" in user_input or "history" in user_input:
        txns = "\n".join([f"{t['date']} - {t['desc']}: ${t['amount']}" for t in user_data["transactions"]])
        response = f"Recent transactions:\n{txns}"

    elif "transfer" in user_input:
        match = re.search(r'transfer \$?(\d+(?:\.\d{1,2})?) to ([a-zA-Z]+)', user_input)
        if match:
            amount = float(match.group(1))
            recipient = match.group(2).capitalize()

            if amount <= user_data["balance"]:
                user_data["balance"] -= amount
                user_data["transactions"].append({
                    "date": "2025-08-20",
                    "desc": f"Transfer to {recipient}",
                    "amount": -amount
                })
                response = f"Transferred ${amount:.2f} to {recipient}. New balance is ${user_data['balance']:.2f}."
            else:
                response = f"Insufficient funds to transfer ${amount:.2f}. Your balance is ${user_data['balance']:.2f}."
        else:
            response = "Please specify the transfer in this format: 'Transfer $amount to Name'."

    else:
        response = "Sorry, I didn't understand. You can ask about balance, transactions, or transfer."

    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)

