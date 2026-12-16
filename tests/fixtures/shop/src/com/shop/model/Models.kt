package com.shop.model

/** A user of the shop. */
data class User(val id: Int, val name: String, var score: Int = 0)

enum class Role(val label: String) {
    ADMIN("admin"),
    GUEST("guest");

    fun display(): String = label.uppercase()
}

sealed interface LoginResult {
    data class Success(val user: User) : LoginResult
    object Failure : LoginResult
}

annotation class Audited

@JvmInline
value class Token(val raw: String)

typealias Users = List<User>
