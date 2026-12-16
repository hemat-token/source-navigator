package com.shop.data

import com.shop.model.LoginResult
import com.shop.model.User
import com.shop.model.Users

interface Repository<T> {
    fun find(id: Int): T?
    fun all(): List<T>
}

abstract class BaseRepository {
    protected val log = mutableListOf<String>()

    open fun record(message: String) {
        log.add(message)
    }
}

/**
 * KDoc mentioning authenticate() must not count as a call.
 */
class UserRepository(private val seed: Users = emptyList()) : BaseRepository(), Repository<User> {
    var hits: Int = 0

    constructor(single: User) : this(listOf(single))

    override fun find(id: Int): User? = seed.firstOrNull { it.id == id }

    override fun all(): List<User> =
        seed

    fun authenticate(id: Int): LoginResult {
        hits += 1
        record("authenticate($id) by ${describe(id)}")
        val user = find(id)
        return if (user != null) LoginResult.Success(user) else LoginResult.Failure
    }

    fun authenticate(name: String): LoginResult =
        seed.firstOrNull { it.name == name }
            ?.let { LoginResult.Success(it) }
            ?: LoginResult.Failure

    private fun describe(id: Int): String = "user #$id"

    companion object {
        const val LIMIT = 10
        fun empty(): UserRepository = UserRepository()
    }
}

object Registry {
    val repository = UserRepository.empty()
}
