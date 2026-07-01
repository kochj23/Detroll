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

    def testContentTypeDefaultsToHtml(self):
        # Regression test for issue #5: some servers send no Content-Type
        # header at all. getheader() then returns None and the "in" checks
        # raise a TypeError; content_type() must fall back to text/html.
        class FakeInfo(object):
            def __init__(self, ct):
                self._ct = ct
            def getheader(self, name, default=None):
                if name == 'Content-Type':
                    return self._ct
                return default
        class FakeResponse(object):
            def __init__(self, ct):
                self._info = FakeInfo(ct)
            def info(self):
                return self._info
        cb = self.irc.getCallback('Detroll')
        self.assertEqual(cb.content_type(FakeResponse(None)), 'text/html')
        self.assertEqual(
            cb.content_type(FakeResponse('image/png')), 'image/png')
        self.assertEqual(
            cb.content_type(FakeResponse('text/html; charset=utf-8')),
            'text/html; charset=utf-8')


# vim:set shiftwidth=4 tabstop=4 expandtab textwidth=79:
