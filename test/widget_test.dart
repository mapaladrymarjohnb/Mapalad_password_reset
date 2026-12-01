import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:project17_password_reset/main.dart';

void main() {
  testWidgets('role gate protects Week 13 workflow actions', (
    WidgetTester tester,
  ) async {
    await tester.pumpWidget(const PasswordResetApp());

    expect(find.text('Password Reset Request Workflow'), findsOneWidget);

    expect(
      find.text(
        'Choose a simulated role above to access its demonstration actions.',
      ),
      findsOneWidget,
    );
    expect(find.text('Create reset request'), findsNothing);

    await tester.tap(find.byKey(const Key('sign-in-accountHolder')));
    await tester.pumpAndSettle();
    expect(find.text('Create reset request'), findsOneWidget);
    expect(find.text('Request queue'), findsNothing);
    expect(
      tester
          .widget<FilledButton>(
            find.widgetWithText(FilledButton, 'Submit reset request'),
          )
          .onPressed,
      isNotNull,
    );

    await tester.tap(find.text('Sign out'));
    await tester.pumpAndSettle();
    await tester.tap(find.byKey(const Key('sign-in-helpDesk')));
    await tester.pumpAndSettle();
    expect(find.text('Request queue'), findsOneWidget);
    expect(
      tester
          .widget<FilledButton>(
            find.widgetWithText(FilledButton, 'Submit reset request'),
          )
          .onPressed,
      isNull,
    );
    expect(
      tester
          .widget<OutlinedButton>(
            find.widgetWithText(OutlinedButton, 'Run expiry check'),
          )
          .onPressed,
      isNotNull,
    );
  });

  testWidgets('Week 13 rejects invalid email before creating a request', (
    WidgetTester tester,
  ) async {
    await tester.pumpWidget(const PasswordResetApp());
    await tester.tap(find.byKey(const Key('sign-in-accountHolder')));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Submit reset request'));
    await tester.pump();
    expect(find.text('Email is required.'), findsOneWidget);
    expect(find.text('Request queue'), findsNothing);
  });
}
