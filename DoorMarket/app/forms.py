from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.utils.translation import gettext_lazy as _
from .models import Comment
from .models import Blog, Category, Product


class BootstrapAuthenticationForm(AuthenticationForm):
    """Форма входа. Надписи полей — на русском (лабораторная работа 3)."""
    username = forms.CharField(max_length=254,
                               label='Логин',
                               widget=forms.TextInput({
                                   'class': 'form-control',
                                   'placeholder': 'Логин'}))
    password = forms.CharField(label=_("Пароль"),
                               widget=forms.PasswordInput({
                                   'class': 'form-control',
                                   'placeholder': 'Пароль'}))


# ЛР 5: форма отзыва демонстрирует текстовый ввод, radio, checkbox, список и textarea.
class FeedbackForm(forms.Form):
    name = forms.CharField(label='Ваше имя', max_length=80)
    email = forms.EmailField(label='Электронная почта', required=False)
    recommend = forms.ChoiceField(
        label='Порекомендуете салон знакомым?',
        choices=(('yes', 'Да'), ('maybe', 'Пока не уверен'), ('no', 'Нет')),
        widget=forms.RadioSelect,
    )
    interests = forms.MultipleChoiceField(
        label='Какие двери вас интересуют?',
        choices=(
            ('interior', 'Межкомнатные'),
            ('entrance', 'Входные'),
            ('sliding', 'Раздвижные системы'),
        ),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )
    rating = forms.ChoiceField(
        label='Оцените сайт',
        choices=(('5', 'Отлично'), ('4', 'Хорошо'), ('3', 'Нормально'), ('2', 'Плохо')),
    )
    wishes = forms.CharField(
        label='Пожелания и комментарии',
        max_length=1000,
        required=False,
        widget=forms.Textarea(attrs={'rows': 4}),
    )


# ЛР 9: ModelForm строит форму комментария по полю text модели Comment.
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        labels = {'text': "Комментарий"}


# ЛР 10: ModelForm принимает файл картинки, загруженный с формой статьи.
class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ('title', 'description', 'image', 'content')
        labels = {
            'title': 'Заголовок',
            'description': 'Краткое содержание',
            'image': 'Картинка',
            'content': 'Полное содержание',
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ('name', 'description')
        labels = {
            'name': 'Название',
            'description': 'Описание',
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ('name', 'short_description', 'full_description', 'price', 'image', 'category')
        labels = {
            'name': 'Название',
            'short_description': 'Краткое описание',
            'full_description': 'Полное описание',
            'price': 'Цена',
            'image': 'Картинка',
            'category': 'Категория',
        }
