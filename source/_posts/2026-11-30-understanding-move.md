---
title: "A small note on C++ move semantics"
date: "2026-11-30 12:00:00"
description: "Why a named rvalue reference behaves like an lvalue, and what std::move actually changes."
categories: ["Learning"]
tags: ["Sample"]
demo: true
comments: false
permalink: "writing/2026-11-30-understanding-move/"
---

*Sample entry — edit this note or replace it with your own writing.*

## The part that feels backwards

An rvalue reference can bind to a temporary. But using its name later produces an lvalue expression:

```cpp
int&& r = 10;
// r has type int&&, but the expression r is an lvalue.
```

The declaration tells us what the reference can bind to. The expression category tells us how a particular use behaves.

## What std::move does

`std::move(r)` makes the expression eligible for moving. It does not perform a resource transfer by itself. A move constructor or move assignment operator can do that work.

```cpp
Word a("hello");
Word b = std::move(a); // the move constructor transfers resources
```

One useful question to keep asking: am I looking at the type of the variable, or the category of the expression?
