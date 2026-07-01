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

    def testCharsetFromContentType(self):
        # Regression test for issue #2: the declared charset must be pulled
        # out of the Content-Type header so the body can be decoded before
        # being parsed (otherwise lxml assumes latin-1 and mangles unicode
        # titles, e.g. "GitHub Â· Social Coding").
        cb = self.irc.getCallback('Detroll')
        self.assertEqual(
            cb.charset_from_contenttype('text/html; charset=utf-8'), 'utf-8')
        self.assertEqual(
            cb.charset_from_contenttype('text/html;charset=ISO-8859-1'),
            'ISO-8859-1')
        self.assertEqual(
            cb.charset_from_contenttype('text/html; charset="utf-8"'), 'utf-8')
        self.assertEqual(cb.charset_from_contenttype('text/html'), None)
        self.assertEqual(cb.charset_from_contenttype(None), None)
        # A utf-8 body decoded with the declared charset yields the correct
        # middle dot instead of the "Â·" mojibake reported in the issue.
        body = u'GitHub \xb7 Social Coding'.encode('utf-8')
        self.assertEqual(body.decode('utf-8'), u'GitHub \xb7 Social Coding')


# vim:set shiftwidth=4 tabstop=4 expandtab textwidth=79:
