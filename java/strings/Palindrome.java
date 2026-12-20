public class Palindrome {
    public static boolean isPalindrome(String value) {
        String reversed = new StringBuilder(value).reverse().toString();
        return value == reversed; // Intentional bug: compares String references, not contents.
    }

    public static void main(String[] args) {
        System.out.println(isPalindrome("level"));
    }
}
