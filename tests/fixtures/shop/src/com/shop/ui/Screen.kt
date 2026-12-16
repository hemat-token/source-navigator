package com.shop.ui

import com.shop.data.Registry
import com.shop.data.UserRepository as Repo
import com.shop.data.UserRepository.Companion.LIMIT
import com.shop.model.*

fun User.badge(): String = "$name ($score)"

val User.isNew: Boolean
    get() = score == 0

fun <T> identity(value: T): T = value

fun unused() {}

class Screen(private val repository: Repo) {
    private val text = """
        banner ${Role.ADMIN.display()} authenticate()
        limit $LIMIT
    """

    @Audited
    fun render(role: Role = Role.GUEST): String {
        // authenticate(1) in a comment is not a call /* nested /* comment */ */
        val result = repository.authenticate(
            identity<Int>(1),
        )
        repository.authenticate("name")
        Registry.repository.hits = 0
        val fake = "authenticate"
        val user = User(1, fake)
        if (user.isNew) user.score = 5
        val names = listOf(user).map(User::badge).map { name -> name.trim() }
        val token = Token(user.badge())
        return when (result) {
            is LoginResult.Success -> result.user.badge() + text
            LoginResult.Failure -> role.display() + names + token.raw
        }
    }
}

fun main() {
    println(Screen(Repo(User(2, "b"))).render(Role.ADMIN))
}
