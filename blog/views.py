from django.shortcuts import render
from django.http import Http404, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse

blog_post = {
    "post1": "This is post 1",
    "post2": "This is post 2",
    "post3": "This is post 3",
    "post4": "This is post 4",
    "post5": "This is post 5",
}

# Create your views here.


def starting_page(request):
    posts = list(blog_post.keys())

    return render(request, "blog/index.html", {
        "posts": posts
    })


def posts(request):
    pass


def post_details(request, post):
    try:
        blog_text = blog_post[post]

        return render(request, "blog/post_template.html", {
            "blog_text": blog_text,
            "blog_name": post.capitalize()
        })
    except:
        raise Http404()
