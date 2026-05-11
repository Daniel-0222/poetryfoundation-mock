from flask_sqlalchemy import SQLAlchemy
import json

db = SQLAlchemy()


class Poet(db.Model):
    __tablename__ = 'poets'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), unique=True, nullable=False)
    birth_year = db.Column(db.Integer)
    death_year = db.Column(db.Integer)
    biography = db.Column(db.Text)
    photo_url = db.Column(db.String(500))
    is_featured = db.Column(db.Boolean, default=False)

    poems = db.relationship('Poem', backref='poet', lazy='dynamic')

    @property
    def life_dates(self):
        if self.birth_year and self.death_year:
            return f"{self.birth_year}\u2013{self.death_year}"
        elif self.birth_year:
            return f"b. {self.birth_year}"
        return ""


class Poem(db.Model):
    __tablename__ = 'poems'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300), nullable=False)
    slug = db.Column(db.String(300), nullable=False)
    text = db.Column(db.Text, nullable=False)
    author_id = db.Column(db.Integer, db.ForeignKey('poets.id'), nullable=False)
    published_date = db.Column(db.String(20))
    is_featured = db.Column(db.Boolean, default=False)
    has_audio = db.Column(db.Boolean, default=False)
    has_poem_guide = db.Column(db.Boolean, default=False)
    _subjects = db.Column('subjects', db.Text, default='[]')
    form = db.Column(db.String(100))

    @property
    def subjects(self):
        try:
            return json.loads(self._subjects) if self._subjects else []
        except (json.JSONDecodeError, TypeError):
            return []

    @subjects.setter
    def subjects(self, value):
        self._subjects = json.dumps(value) if value else '[]'

    @property
    def excerpt(self):
        lines = self.text.strip().split('\n')
        excerpt_lines = lines[:4]
        result = '\n'.join(excerpt_lines)
        if len(lines) > 4:
            result += '\n...'
        return result


collection_poems = db.Table(
    'collection_poems',
    db.Column('collection_id', db.Integer, db.ForeignKey('collections.id'), primary_key=True),
    db.Column('poem_id', db.Integer, db.ForeignKey('poems.id'), primary_key=True)
)


class Collection(db.Model):
    __tablename__ = 'collections'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), unique=True, nullable=False)
    description = db.Column(db.Text)
    image_url = db.Column(db.String(500))

    poems = db.relationship('Poem', secondary=collection_poems, backref='collections',
                            lazy='dynamic')


class Article(db.Model):
    __tablename__ = 'articles'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300), nullable=False)
    slug = db.Column(db.String(300), unique=True, nullable=False)
    author_name = db.Column(db.String(200))
    published_date = db.Column(db.String(20))
    content = db.Column(db.Text)
    article_type = db.Column(db.String(50))  # essay, review, remembrance
    excerpt = db.Column(db.Text)


class PoemSubject(db.Model):
    __tablename__ = 'poem_subjects'

    id = db.Column(db.Integer, primary_key=True)
    poem_id = db.Column(db.Integer, db.ForeignKey('poems.id'), nullable=False)
    subject = db.Column(db.String(100), nullable=False)

    poem = db.relationship('Poem', backref='poem_subjects')
