// SOURCE NAVIGATION [sn]
// ID: sym_eb17fc84abf6
// TYPE: FUNCTION
// NAME: authenticate
// REFERENCED BY:
//   - Login.kt:4 [CALL]
// CONFIDENCE: HIGH
// END SOURCE NAVIGATION [sn]
fun authenticate(user: String) = user.isNotEmpty()

// SOURCE NAVIGATION [sn]
// ID: sym_46d38946ddd0
// TYPE: FUNCTION
// NAME: main
// REFERENCED BY: (no resolved references)
// END SOURCE NAVIGATION [sn]
fun main() {
    // SOURCE NAVIGATION [sn]
    // TARGET: Login.kt:1
    // SYMBOL: authenticate
    // TYPE: FUNCTION
    // RELATION: CALL
    // CONFIDENCE: HIGH
    // END SOURCE NAVIGATION [sn]
    authenticate("ana")
}
