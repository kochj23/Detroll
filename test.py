###
# Copyright (c) 2012, James Tatum
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
#   * Redistributions of source code must retain the above copyright notice,
#     this list of conditions, and the following disclaimer.
#   * Redistributions in binary form must reproduce the above copyright notice,
#     this list of conditions, and the following disclaimer in the
#     documentation and/or other materials provided with the distribution.
#   * Neither the name of the author of this software nor the name of
#     contributors to this software may be used to endorse or promote products
#     derived from this software without specific prior written consent.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
# ARE DISCLAIMED.  IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE
# LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
# CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
# SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
# INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
# CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
# ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.
###

from supybot.test import *

class DetrollTestCase(PluginTestCase):
    plugins = ('Detroll',)

    def testStripFragment(self):
        # Regression test for issue #3: a link that only differs from the
        # final URL by its #fragment must not be reported as a redirect.
        cb = self.irc.getCallback('Detroll')
        self.assertEqual(
            cb.strip_fragment('https://wiki.mozilla.org/Buildbot/Talos#tp5'),
            'https://wiki.mozilla.org/Buildbot/Talos')
        # A request URL with a fragment and the fragment-less URL the server
        # actually resolves to compare equal once fragments are stripped.
        self.assertEqual(
            cb.strip_fragment('https://wiki.mozilla.org/Buildbot/Talos#tp5'),
            cb.strip_fragment('https://wiki.mozilla.org/Buildbot/Talos'))
        # URLs without a fragment are returned unchanged, and query strings
        # are preserved.
        self.assertEqual(
            cb.strip_fragment('http://example.com/a?b=c'),
            'http://example.com/a?b=c')


# vim:set shiftwidth=4 tabstop=4 expandtab textwidth=79:
