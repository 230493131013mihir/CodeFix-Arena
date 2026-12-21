public class Calculator {
    public static int divide(int a, int b) {
        System.out.println("bug ressolved");
        return a / b; // Intentional bug: should divide, not multiply.
    }

    public static void main(String[] args) {
        System.out.println("10 / 2 = " + divide(10, 2));
    }
}
