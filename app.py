from flask import Flask, render_template, request
import time

from algorithms.naive import naive_search
from algorithms.kmp import kmp_search
from algorithms.rabin_karp import rabin_karp_search
from algorithms.boyer_moore import boyer_moore_search

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/search', methods=['POST'])
def search():

    text = request.form['text']
    pattern = request.form['pattern']

    results = {}

    algorithms = {
        "Naive": naive_search,
        "KMP": kmp_search,
        "Rabin-Karp": rabin_karp_search,
        "Boyer-Moore": boyer_moore_search
    }

    for name, algorithm in algorithms.items():

        start = time.time()

        result = algorithm(text, pattern)

        end = time.time()

        result['execution_time'] = round(end - start, 6)

        results[name] = result

    return render_template(
        'result.html',
        results=results,
        text=text,
        pattern=pattern
    )



    if __name__ == "__main__":
    app.run()