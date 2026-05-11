from flask import Flask, render_template, request, jsonify, redirect, url_for
from config import Config
from models import db, Poet, Poem, Collection, Article, PoemSubject
import random

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)


def init_db():
    with app.app_context():
        db.create_all()
        if Poem.query.count() == 0:
            from seed_data import seed_database
            seed_database(db)


# --- Main Routes ---

@app.route('/')
def index():
    featured_poems = Poem.query.filter_by(is_featured=True).limit(6).all()
    if not featured_poems:
        featured_poems = Poem.query.limit(6).all()
    latest_articles = Article.query.order_by(Article.published_date.desc()).limit(3).all()
    poem_of_day = Poem.query.order_by(db.func.random()).first()
    return render_template('index.html',
                           featured_poems=featured_poems,
                           latest_articles=latest_articles,
                           poem_of_day=poem_of_day)


@app.route('/poems')
def poems_listing():
    page = request.args.get('page', 1, type=int)
    poem_of_day = Poem.query.filter_by(is_featured=True).order_by(db.func.random()).first()
    if not poem_of_day:
        poem_of_day = Poem.query.order_by(db.func.random()).first()
    audio_poem = Poem.query.filter_by(has_audio=True).order_by(db.func.random()).first()
    featured_poems = Poem.query.filter_by(is_featured=True).limit(3).all()
    all_poems = Poem.query.paginate(page=page, per_page=app.config['POEMS_PER_PAGE'])
    return render_template('poems.html',
                           poem_of_day=poem_of_day,
                           audio_poem=audio_poem,
                           featured_poems=featured_poems,
                           poems=all_poems)


@app.route('/poems/<int:poem_id>/<slug>')
def poem_detail(poem_id, slug):
    poem = Poem.query.get_or_404(poem_id)
    related_poems = Poem.query.filter(
        Poem.author_id == poem.author_id,
        Poem.id != poem.id
    ).limit(5).all()
    return render_template('poem_detail.html', poem=poem, related_poems=related_poems)


@app.route('/poets')
def poets_listing():
    page = request.args.get('page', 1, type=int)
    featured_poets = Poet.query.filter_by(is_featured=True).limit(4).all()
    all_poets = Poet.query.paginate(page=page, per_page=app.config['POETS_PER_PAGE'])
    return render_template('poets.html', featured_poets=featured_poets, poets=all_poets)


@app.route('/poets/<slug>')
def poet_detail(slug):
    poet = Poet.query.filter_by(slug=slug).first_or_404()
    poems = poet.poems.all()
    related_collections = Collection.query.limit(4).all()
    return render_template('poet_detail.html', poet=poet, poems=poems,
                           related_collections=related_collections)


@app.route('/search')
def search():
    query = request.args.get('query', '').strip()
    tab = request.args.get('tab', 'all')
    page = request.args.get('page', 1, type=int)
    sort = request.args.get('sort', 'relevance')
    subject_filter = request.args.get('subject', '')

    results = {'poems': [], 'poets': [], 'articles': [], 'collections': []}
    counts = {'poems': 0, 'articles': 0, 'authors': 0, 'collections': 0, 'all': 0}

    if query:
        search_term = f'%{query}%'

        poem_q = Poem.query.filter(
            db.or_(
                Poem.title.ilike(search_term),
                Poem.text.ilike(search_term)
            )
        )
        if subject_filter:
            poem_q = poem_q.filter(Poem._subjects.ilike(f'%{subject_filter}%'))

        results['poems'] = poem_q.all()
        counts['poems'] = len(results['poems'])

        results['poets'] = Poet.query.filter(
            db.or_(
                Poet.name.ilike(search_term),
                Poet.biography.ilike(search_term)
            )
        ).all()
        counts['authors'] = len(results['poets'])

        results['articles'] = Article.query.filter(
            db.or_(
                Article.title.ilike(search_term),
                Article.content.ilike(search_term),
                Article.excerpt.ilike(search_term)
            )
        ).all()
        counts['articles'] = len(results['articles'])

        results['collections'] = Collection.query.filter(
            db.or_(
                Collection.title.ilike(search_term),
                Collection.description.ilike(search_term)
            )
        ).all()
        counts['collections'] = len(results['collections'])

        counts['all'] = counts['poems'] + counts['authors'] + counts['articles'] + counts['collections']

    # Get all subjects for filter sidebar
    subjects = db.session.query(PoemSubject.subject).distinct().order_by(PoemSubject.subject).all()
    subjects = [s[0] for s in subjects]

    return render_template('search.html',
                           query=query, tab=tab, results=results,
                           counts=counts, page=page, sort=sort,
                           subjects=subjects, subject_filter=subject_filter)


@app.route('/collections')
def collections_listing():
    collections = Collection.query.all()
    return render_template('collections.html', collections=collections)


@app.route('/collections/<slug>')
def collection_detail(slug):
    collection = Collection.query.filter_by(slug=slug).first_or_404()
    poems = collection.poems.all()
    return render_template('collection_detail.html', collection=collection, poems=poems)


@app.route('/articles')
def articles_listing():
    tab = request.args.get('tab', 'recent')
    page = request.args.get('page', 1, type=int)

    query = Article.query
    if tab == 'essays':
        query = query.filter_by(article_type='essay')
    elif tab == 'reviews':
        query = query.filter_by(article_type='review')
    elif tab == 'remembrances':
        query = query.filter_by(article_type='remembrance')

    articles = query.order_by(Article.published_date.desc()).paginate(
        page=page, per_page=app.config['ARTICLES_PER_PAGE'])
    return render_template('articles.html', articles=articles, tab=tab)


@app.route('/articles/<slug>')
def article_detail(slug):
    article = Article.query.filter_by(slug=slug).first_or_404()
    related_articles = Article.query.filter(
        Article.id != article.id,
        Article.article_type == article.article_type
    ).limit(3).all()
    return render_template('article_detail.html', article=article,
                           related_articles=related_articles)


# --- Env Support Routes ---

@app.route('/env/reset')
def env_reset():
    db.drop_all()
    db.create_all()
    from seed_data import seed_database
    seed_database(db)
    return jsonify({'status': 'reset', 'message': 'Database reset to seed state'})


@app.route('/env/state')
def env_state():
    return jsonify({
        'poems_count': Poem.query.count(),
        'poets_count': Poet.query.count(),
        'articles_count': Article.query.count(),
        'collections_count': Collection.query.count(),
        'featured_poems': Poem.query.filter_by(is_featured=True).count(),
        'audio_poems': Poem.query.filter_by(has_audio=True).count(),
    })


@app.route('/env/poems/count')
def env_poems_count():
    return jsonify({'count': Poem.query.count()})


@app.route('/env/search_index')
def env_search_index():
    poems = Poem.query.all()
    index = []
    for p in poems:
        index.append({
            'id': p.id,
            'title': p.title,
            'author': p.poet.name if p.poet else 'Unknown',
            'subjects': p.subjects
        })
    return jsonify({'index': index, 'total': len(index)})


# --- Error Handlers ---

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
