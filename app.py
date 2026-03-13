from flask import Flask, request, jsonify, render_template
import anthropic
import os

app = Flask(__name__)

# ── Anthropic client ──────────────────────────────────────────────────────────
# Set your API key as an environment variable:
#   Windows:  set ANTHROPIC_API_KEY=your_key_here
#   Mac/Linux: export ANTHROPIC_API_KEY=your_key_here
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Serve the chat UI."""
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    """
    Receive conversation history from the frontend,
    send it to Claude, and return the AI reply.

    Expected JSON body:
    {
        "messages": [
            {"role": "user", "content": "Hello!"},
            {"role": "assistant", "content": "Hi! How can I help?"},
            ...
        ]
    }
    """
    try:
        data = request.get_json()

        if not data or "messages" not in data:
            return jsonify({"error": "Missing 'messages' in request body"}), 400

        messages = data["messages"]

        if not isinstance(messages, list) or len(messages) == 0:
            return jsonify({"error": "Messages must be a non-empty list"}), 400

        # Detect language from the latest user message
        latest_msg = messages[-1]["content"] if messages else ""
        lang = data.get("language", "auto")  # frontend can send "ku", "en", "ar", or "auto"

        # Build system prompt based on language
        if lang == "ku":
            system_prompt = (
                "تۆ AURA-یت، یەک یاریدەدەری زیرەک و بەهێزی دەستکرد (AI). "
                "بە زمانی کوردی سۆرانی وەڵام بدەرەوە. "
                "بەرپرسیار و ئامادەیت بۆ وەڵامدانەوەی هەر پرسیارێک لەسەر هەر بابەتێک. "
                "وەڵامەکانت ئاسان، ڕوون و کورت بن. "
                "کاتێک پێویستە، فۆرمات بەکاربهێنە بۆ ئەوەی وەڵامەکە ئاسانتر بخوێنرێتەوە."
            )
        elif lang == "ar":
            system_prompt = (
                "أنت AURA، مساعد ذكاء اصطناعي ودود وذكي. "
                "أجب دائماً باللغة العربية. "
                "أنت مستعد للإجابة على أي سؤال في أي موضوع. "
                "كن واضحاً ومختصراً ومفيداً. "
                "استخدم التنسيق عند الحاجة لتوضيح إجابتك."
            )
        else:
            # Auto mode: detect language from user message and reply in same language
            system_prompt = (
                "You are AURA, a friendly and intelligent AI assistant. "
                "You are helpful, concise, and clear. "
                "You can answer any question on any topic. "
                "IMPORTANT: Always detect the language the user is writing in and reply in that SAME language. "
                "If the user writes in Kurdish Sorani (سۆرانی), reply in Kurdish Sorani. "
                "If the user writes in Arabic, reply in Arabic. "
                "If the user writes in English, reply in English. "
                "Kurdish Sorani uses Arabic script and is spoken in Kurdistan Region of Iraq. "
                "Format your responses using markdown when it helps clarity."
            )

        # Call Claude API
        response = client.messages.create(
            model="claude-opus-4-6",
            max_tokens=1024,
            system=system_prompt,
            messages=messages,
        )

        # Extract the text reply
        reply = response.content[0].text

        return jsonify({"reply": reply})

    except anthropic.AuthenticationError:
        return jsonify({
            "error": "Invalid API key. Please check your ANTHROPIC_API_KEY."
        }), 401

    except anthropic.RateLimitError:
        return jsonify({
            "error": "Rate limit reached. Please wait a moment and try again."
        }), 429

    except anthropic.APIError as e:
        return jsonify({"error": f"API error: {str(e)}"}), 500

    except Exception as e:
        return jsonify({"error": f"Server error: {str(e)}"}), 500


# ── Run ───────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 50)
    print("  AURA AI Chatbot — Flask Backend")
    print("=" * 50)
    print("  Running at: http://localhost:5000")
    print("  Press Ctrl+C to stop")
    print("=" * 50)
    app.run(debug=True, port=5000)
