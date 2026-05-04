# from django.shortcuts import render
# from django.http import JsonResponse


# def fibonacci_sequence(n):
#     """Generate Fibonacci sequence up to n terms"""
#     a, b = 0, 1
#     sequence = []
#     for _ in range(n):
#         sequence.append(a)
#         a, b = b, a + b
#     return sequence


# def home(request):
#     """Main spiral visualizer page"""
#     return render(request, 'spiral/home.html', {
#         'sequence': fibonacci_sequence(10),
#         'golden_ratio': 1.618033988749895,
#     })


# def fibonacci_api(request, n):
#     """API endpoint returning Fibonacci numbers as JSON"""
#     if n > 50:
#         n = 50  # safety limit
#     return JsonResponse({
#         'n': n,
#         'sequence': fibonacci_sequence(n),
#         'ratio': fibonacci_sequence(n)[-1] / fibonacci_sequence(n)[-2] if n > 2 else None
#     })


from django.shortcuts import render

def fibonacci(n):
    a, b = 0, 1
    seq = []
    for _ in range(n):
        seq.append(a)
        a, b = b, a + b
    return seq

def home(request):
    return render(request, 'spiral/home.html', {
        'sequence': fibonacci(10),
        'golden_ratio': 1.618033988749895,
    })