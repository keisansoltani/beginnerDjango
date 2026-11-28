from django.shortcuts import render

def blog_home(request):
    return render(request,"blog pages/blog-home.html")

def blog_single(request):
    context={'title':'test title','content':'    Lorem ipsum dolor sit amet consectetur adipisicing elit. Delectus, fugit iusto laudantium debitis omnis, molestias quo ratione doloremque mollitia eveniet ex esse tempora, sunt iure? Autem explicabo, eligendi voluptas temporibus dolorum quia, culpa vero dicta magni, reprehenderit ut doloribus vel iusto? Eaque omnis quidem autem, debitis placeat facilis unde? Quaerat laborum dicta reiciendis velit aliquid perferendis accusantium optio sunt illo beatae. Enim, consequuntur sit quod magni reiciendis necessitatibus, ea doloribus ratione quibusdam maxime corrupti veritatis mollitia consectetur! Omnis perferendis earum qui, nihil commodi repellendus consectetur veritatis soluta voluptate, hic nobis magni impedit aspernatur vero officiis porro cupiditate! Corporis, voluptatum iusto.'}
    return render(request,"blog pages/blog-single.html",context)


