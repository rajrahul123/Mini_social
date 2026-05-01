from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required

from .models import Profile, Post, Comment, Follow, Notification, Message, Reel, Story


# ---------------- HOME PAGE ----------------
@login_required
def home(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'posts': posts})
 


# ---------------- REGISTER ----------------
def register(request):
    form = UserCreationForm()

    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()

            # Create profile automatically
            Profile.objects.create(user=user)

            login(request, user)
            return redirect('home')

    return render(request, 'register.html', {'form': form})


# ---------------- LOGIN ----------------
def user_login(request):

    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')

    return render(request, 'login.html')


# ---------------- LOGOUT ----------------
def user_logout(request):
    logout(request)
    return redirect('login')


# ---------------- CREATE POST ----------------
@login_required
def create_post(request):

    if request.method == "POST":
        content = request.POST['content']

        Post.objects.create(
            user=request.user,
            content=content
        )

    return redirect('home')


# ---------------- LIKE POST ----------------
@login_required
def like_post(request, id):

    post = get_object_or_404(Post, id=id)

    if request.user not in post.likes.all():
        post.likes.add(request.user)

        Notification.objects.create(
            user=post.user,
            message=f"{request.user.username} liked your post"
        )

    return redirect('home')


# ---------------- COMMENT POST ----------------
@login_required
def comment_post(request, id):

    if request.method == "POST":

        text = request.POST['text']
        post = get_object_or_404(Post, id=id)

        Comment.objects.create(
            post=post,
            user=request.user,
            text=text
        )

        Notification.objects.create(
            user=post.user,
            message=f"{request.user.username} commented on your post"
        )

    return redirect('home')


# ---------------- FOLLOW USER ----------------
@login_required
def follow_user(request, id):

    user_to_follow = get_object_or_404(User, id=id)

    if user_to_follow != request.user:

        Follow.objects.get_or_create(
            follower=request.user,
            following=user_to_follow
        )

        Notification.objects.create(
            user=user_to_follow,
            message=f"{request.user.username} started following you"
        )

    return redirect('profile', id=id)


# ---------------- PROFILE PAGE ----------------
@login_required
def profile(request, id):

    user_profile = get_object_or_404(User, id=id)

    profile, created = Profile.objects.get_or_create(
        user=user_profile
    )

    posts = Post.objects.filter(user=user_profile).order_by('-created_at')

    followers = Follow.objects.filter(
        following=user_profile
    ).count()

    following = Follow.objects.filter(
        follower=user_profile
    ).count()

    context = {
        'user_profile': user_profile,
        'profile': profile,
        'posts': posts,
        'followers': followers,
        'following': following
    }

    return render(request, 'profile.html', context)   


# ---------------- CHAT ----------------
@login_required
def chat(request, user_id):

    other_user = get_object_or_404(User, id=user_id)

    if request.method == "POST":
        text = request.POST['text']

        Message.objects.create(
            sender=request.user,
            receiver=other_user,
            text=text
        )

    messages = Message.objects.filter(
        sender=request.user,
        receiver=other_user
    ) | Message.objects.filter(
        sender=other_user,
        receiver=request.user
    )

    messages = messages.order_by('timestamp')

    return render(request, 'chat.html', {
        'messages': messages,
        'other_user': other_user
    })


# ---------------- FRIEND SUGGESTIONS ----------------
@login_required
def suggestions(request):

    users = User.objects.exclude(id=request.user.id)

    return render(request, 'suggestions.html', {
        'users': users
    })


# ---------------- NOTIFICATIONS ----------------
@login_required
def notifications(request):

    notes = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'notifications.html', {
        'notes': notes
    })



@login_required
def edit_profile(request):
    profile = Profile.objects.get(user=request.user)

    if request.method == "POST":
        profile.bio = request.POST['bio']

        if 'profile_pic' in request.FILES:
            profile.profile_pic = request.FILES['profile_pic']

        profile.save()
        return redirect('profile', id=request.user.id)

    return render(request, 'edit_profile.html', {'profile': profile})